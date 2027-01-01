"""Focused tests for the standalone CurrencyAI inference pipeline."""
from __future__ import annotations

import json
import io
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

import numpy as np
from PIL import Image

from app.inference import (
    CurrencyPredictor,
    ImagePreparationError,
    LabelMappingError,
    ModelLoadError,
    PredictionError,
    PredictionResult,
    get_predictor,
    prepare_image,
)

PROJECT_ROOT = Path(__file__).resolve().parents[1]
EXPECTED_LABELS = {0: "1JD", 1: "5JD", 2: "10JD", 3: "20JD", 4: "50JD"}


class FakeInterpreter:
    """Small interpreter stub for output-validation error tests."""

    def __init__(self, output: np.ndarray) -> None:
        self.output = output

    def allocate_tensors(self) -> None:
        pass

    def get_input_details(self) -> list[dict[str, object]]:
        return [{"index": 0, "shape": np.array([1, 224, 224, 3])}]

    def get_output_details(self) -> list[dict[str, object]]:
        return [{"index": 1, "shape": np.array([1, 5])}]

    def set_tensor(self, _index: int, _batch: np.ndarray) -> None:
        pass

    def invoke(self) -> None:
        pass

    def get_tensor(self, _index: int) -> np.ndarray:
        return self.output


class InferencePipelineTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        # Exercise real model and label loading once for the suite.
        cls.predictor = get_predictor()

    def test_model_initialization_and_real_label_loading(self) -> None:
        self.assertTrue(self.predictor.model_path.is_file())
        self.assertEqual(self.predictor.labels, EXPECTED_LABELS)
        self.assertEqual(self.predictor.model.output_shape, (None, 5))
        self.assertIs(get_predictor(), self.predictor)

    def test_rgb_conversion_resize_batch_dtype_and_range(self) -> None:
        rgba = Image.new("RGBA", (31, 17), (12, 90, 240, 80))
        batch = prepare_image(rgba)

        self.assertEqual(batch.shape, (1, 224, 224, 3))
        self.assertEqual(batch.dtype, np.float32)
        self.assertGreaterEqual(float(batch.min()), 0.0)
        self.assertLessEqual(float(batch.max()), 255.0)
        np.testing.assert_allclose(batch[0, 100, 100], [12.0, 90.0, 240.0], atol=1.0)

    def test_actual_model_prediction_structure_and_probability_checks(self) -> None:
        result = self.predictor.predict(Image.new("RGB", (224, 224), (0, 0, 0)))

        self.assertIsInstance(result, PredictionResult)
        self.assertIn(result.denomination, EXPECTED_LABELS.values())
        self.assertEqual(result.denomination, EXPECTED_LABELS[result.class_index])
        self.assertEqual(len(result.probabilities), 5)
        values = np.asarray(list(result.probabilities.values()), dtype=np.float64)
        self.assertTrue(np.isfinite(values).all())
        self.assertAlmostEqual(float(values.sum()), 1.0, places=5)
        self.assertEqual(result.confidence, result.probabilities[result.denomination])
        self.assertGreaterEqual(result.confidence, 0.0)
        self.assertLessEqual(result.confidence, 1.0)

    def test_float32_runtime_matches_saved_keras_probabilities(self) -> None:
        image = Image.new("RGB", (224, 224), (82, 107, 255))
        batch = prepare_image(image)
        keras_probabilities = self.predictor.model.predict_on_batch(batch)
        lite_result = self.predictor.predict(image)
        lite_probabilities = np.asarray(
            [lite_result.probabilities[self.predictor.labels[index]] for index in range(5)],
            dtype=np.float32,
        ).reshape(1, 5)

        np.testing.assert_allclose(lite_probabilities, keras_probabilities, rtol=1e-4, atol=2e-5)
        self.assertEqual(int(np.argmax(lite_probabilities)), int(np.argmax(keras_probabilities)))

    def test_invalid_image_is_rejected(self) -> None:
        with self.assertRaisesRegex(ImagePreparationError, "Expected a PIL"):
            prepare_image("not an image")  # type: ignore[arg-type]

    def test_missing_model_reports_clear_error(self) -> None:
        with self.assertRaisesRegex(ModelLoadError, "Trained model file was not found"):
            CurrencyPredictor(model_path=PROJECT_ROOT / "models" / "missing.keras")

    def test_model_loader_failure_reports_clear_error(self) -> None:
        def fail_loader(*_args: object, **_kwargs: object) -> object:
            raise OSError("invalid model archive")

        with self.assertRaisesRegex(ModelLoadError, "invalid model archive"):
            CurrencyPredictor(model_loader=fail_loader)

    def test_unreadable_pil_image_reports_clear_error(self) -> None:
        image = Image.new("RGB", (8, 8))
        image.close()
        with self.assertRaisesRegex(ImagePreparationError, "unreadable or cannot be converted"):
            prepare_image(image)

    def test_invalid_label_mapping_is_rejected(self) -> None:
        with (
            patch("app.inference.Path.is_file", return_value=True),
            patch(
                "app.inference.Path.open",
                return_value=io.StringIO(json.dumps({"0": "1JD"})),
            ),
        ):
            with self.assertRaisesRegex(LabelMappingError, "exactly the string keys"):
                CurrencyPredictor(labels_path=PROJECT_ROOT / "models" / "temporary-labels.json")

    def test_unexpected_and_non_finite_model_outputs_are_rejected(self) -> None:
        cases = (
            (np.zeros((1, 4)), r"expected \(1, 5\)"),
            (np.array([[0.1, 0.1, np.nan, 0.4, 0.4]]), "non-finite"),
        )
        for output, message in cases:
            fake_model = Mock(output_shape=(None, 5))
            fake_model.predict.return_value = output
            predictor = CurrencyPredictor(
                model_path=PROJECT_ROOT / "models" / "currency_model.keras",
                labels_path=PROJECT_ROOT / "models" / "class_labels.json",
                model_loader=lambda *_args, _model=fake_model, **_kwargs: _model,
                interpreter_factory=lambda _model, _output=output: FakeInterpreter(_output),
            )
            with self.subTest(message=message):
                with self.assertRaisesRegex(PredictionError, message):
                    predictor.predict(Image.new("RGB", (16, 16)))


if __name__ == "__main__":
    unittest.main()
