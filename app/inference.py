"""Load CurrencyAI's trained classifier and run single-image inference.

The saved model contains MobileNetV2 preprocessing. Images passed to this
module are resized and converted to float32 RGB in the original 0..255 range,
with no additional normalization.
"""
from __future__ import annotations

import json
import os
import threading
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
from typing import Any, Callable

import numpy as np
from PIL import Image, ImageOps
import tensorflow as tf

IMAGE_SIZE = (224, 224)
EXPECTED_CLASS_COUNT = 5
PROJECT_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_MODEL_PATH = PROJECT_ROOT / "models" / "currency_model.keras"
DEFAULT_LABELS_PATH = PROJECT_ROOT / "models" / "class_labels.json"


class InferenceError(RuntimeError):
    """Base class for errors suitable for later display by an application."""


class LabelMappingError(InferenceError):
    """Raised when the class-label JSON is absent or invalid."""


class ModelLoadError(InferenceError):
    """Raised when the trained model cannot be loaded or validated."""


class ImagePreparationError(InferenceError):
    """Raised when an input image cannot be converted to model input."""


class PredictionError(InferenceError):
    """Raised when inference returns invalid or unexpected results."""


@dataclass(frozen=True)
class PredictionResult:
    """One prediction with unrounded confidence and every class probability."""

    denomination: str
    confidence: float
    class_index: int
    probabilities: dict[str, float]


def prepare_image(image: Image.Image) -> np.ndarray:
    """Return a float32 RGB batch shaped (1, 224, 224, 3), values in [0, 255]."""
    if not isinstance(image, Image.Image):
        raise ImagePreparationError(
            "Expected a PIL.Image.Image. Open and decode the image before prediction."
        )
    try:
        image.load()
        prepared = ImageOps.exif_transpose(image).convert("RGB")
        prepared = prepared.resize(IMAGE_SIZE, resample=Image.Resampling.BILINEAR)
        pixels = np.asarray(prepared, dtype=np.float32)
    except Exception as exc:
        raise ImagePreparationError(
            f"The supplied image is unreadable or cannot be converted to RGB: {exc}"
        ) from exc

    # RGB conversion is bounded already; clipping makes the input contract explicit.
    pixels = np.clip(pixels, 0.0, 255.0).astype(np.float32, copy=False)
    batch = np.expand_dims(pixels, axis=0)
    if batch.shape != (1, 224, 224, 3):
        raise ImagePreparationError(
            f"Prepared image has unexpected shape {batch.shape}; expected (1, 224, 224, 3)."
        )
    return batch


def _load_labels(path: Path) -> dict[int, str]:
    """Read the project's string-keyed JSON class mapping and validate it."""
    if not path.is_file():
        raise LabelMappingError(f"Class-label file was not found: {path}")
    try:
        with path.open("r", encoding="utf-8") as label_file:
            raw_labels = json.load(label_file)
    except (OSError, json.JSONDecodeError, UnicodeDecodeError) as exc:
        raise LabelMappingError(f"Could not read class-label JSON at {path}: {exc}") from exc

    if not isinstance(raw_labels, dict):
        raise LabelMappingError("Class-label JSON must be an object keyed by class index.")
    expected_keys = {str(index) for index in range(EXPECTED_CLASS_COUNT)}
    if set(raw_labels) != expected_keys:
        raise LabelMappingError(
            "Class-label JSON must contain exactly the string keys "
            f"{sorted(expected_keys)}; found {sorted(map(str, raw_labels))}."
        )

    labels: dict[int, str] = {}
    for key in expected_keys:
        label = raw_labels[key]
        if not isinstance(label, str) or not label.strip():
            raise LabelMappingError(f"Class label for index {key} must be a non-empty string.")
        labels[int(key)] = label.strip()
    if len(set(labels.values())) != EXPECTED_CLASS_COUNT:
        raise LabelMappingError("Class labels must be unique.")
    return labels


class CurrencyPredictor:
    """Validated trained model and class mapping for single-image inference."""

    def __init__(
        self,
        model_path: str | Path = DEFAULT_MODEL_PATH,
        labels_path: str | Path = DEFAULT_LABELS_PATH,
        *,
        model_loader: Callable[..., Any] | None = None,
        interpreter_factory: Callable[[Any], Any] | None = None,
    ) -> None:
        self.model_path = Path(model_path).expanduser().resolve()
        self.labels_path = Path(labels_path).expanduser().resolve()
        self.labels = _load_labels(self.labels_path)
        if not self.model_path.is_file():
            raise ModelLoadError(f"Trained model file was not found: {self.model_path}")

        loader = model_loader or tf.keras.models.load_model
        try:
            self.model = loader(self.model_path, compile=False)
        except Exception as exc:
            raise ModelLoadError(
                f"Could not load trained model at {self.model_path}: {exc}"
            ) from exc

        output_shape = getattr(self.model, "output_shape", None)
        if isinstance(output_shape, list) or output_shape is None:
            raise ModelLoadError(
                f"Model must have one output tensor; found output shape {output_shape!r}."
            )
        try:
            output_classes = int(output_shape[-1])
        except (TypeError, ValueError, IndexError) as exc:
            raise ModelLoadError(
                f"Model output shape is not a class-probability tensor: {output_shape!r}."
            ) from exc
        if output_classes != len(self.labels):
            raise ModelLoadError(
                f"Model outputs {output_classes} classes but the label mapping contains "
                f"{len(self.labels)} labels."
            )

        try:
            if interpreter_factory is None:
                converter = tf.lite.TFLiteConverter.from_keras_model(self.model)
                lite_model = converter.convert()
                self._interpreter = tf.lite.Interpreter(
                    model_content=lite_model,
                    num_threads=min(4, max(1, os.cpu_count() or 1)),
                )
            else:
                self._interpreter = interpreter_factory(self.model)
            self._interpreter.allocate_tensors()
            inputs = self._interpreter.get_input_details()
            outputs = self._interpreter.get_output_details()
            if len(inputs) != 1 or len(outputs) != 1:
                raise ValueError("Converted runtime must expose one input and one output.")
            input_shape = tuple(int(dimension) for dimension in inputs[0]["shape"])
            output_shape = tuple(int(dimension) for dimension in outputs[0]["shape"])
            if input_shape != (1, 224, 224, 3):
                raise ValueError(f"Converted runtime input shape is {input_shape}.")
            if output_shape != (1, len(self.labels)):
                raise ValueError(f"Converted runtime output shape is {output_shape}.")
            self._input_index = int(inputs[0]["index"])
            self._output_index = int(outputs[0]["index"])
        except Exception as exc:
            raise ModelLoadError(
                f"Could not prepare the float32 CPU inference runtime from "
                f"{self.model_path}: {exc}"
            ) from exc

        self._interpreter_lock = threading.Lock()

    def predict(self, image: Image.Image) -> PredictionResult:
        """Predict one PIL image with the cached float32 CPU interpreter."""
        batch = prepare_image(image)
        try:
            with self._interpreter_lock:
                self._interpreter.set_tensor(self._input_index, batch)
                self._interpreter.invoke()
                output = self._interpreter.get_tensor(self._output_index)
        except Exception as exc:
            raise PredictionError(f"Model inference failed: {exc}") from exc

        try:
            probabilities = np.asarray(output, dtype=np.float32)
        except (TypeError, ValueError) as exc:
            raise PredictionError(f"Model returned non-numeric class probabilities: {exc}") from exc
        expected_shape = (1, len(self.labels))
        if probabilities.shape != expected_shape:
            raise PredictionError(
                f"Model returned shape {probabilities.shape}; expected {expected_shape}."
            )
        scores = probabilities[0]
        if not np.isfinite(scores).all():
            raise PredictionError("Model returned non-finite class probabilities.")
        if np.any(scores < 0.0) or np.any(scores > 1.0):
            raise PredictionError("Model returned probabilities outside the 0..1 range.")
        if not np.isclose(scores.sum(), 1.0, rtol=1e-4, atol=1e-4):
            raise PredictionError(
                f"Model class probabilities sum to {scores.sum():.8g}, not approximately 1."
            )

        class_index = int(np.argmax(scores))
        return PredictionResult(
            denomination=self.labels[class_index],
            confidence=float(scores[class_index]),
            class_index=class_index,
            probabilities={
                self.labels[index]: float(scores[index]) for index in range(len(scores))
            },
        )


@lru_cache(maxsize=1)
def get_predictor() -> CurrencyPredictor:
    """Return the process-wide predictor, loading model and labels only once."""
    return CurrencyPredictor()
