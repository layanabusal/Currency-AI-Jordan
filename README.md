# CurrencyAI — Real-Time Jordanian Banknote Recognition

CurrencyAI is a university pattern-recognition project that classifies images of Jordanian banknotes. The application provides an image-upload workflow backed by a MobileNetV2 transfer-learning model and displays the predicted denomination with the model's confidence.

The classifier has five output classes: **1, 5, 10, 20, and 50 JOD**. It is designed for these denominations only.

## Features

- Upload a banknote image through a Gradio interface and view its image preview.
- Classify the image as one of the five supported Jordanian banknote denominations.
- Display the predicted denomination and its softmax confidence.
- Run inference through a TensorFlow Lite CPU interpreter created from the saved Keras model when the application starts.
- Use a responsive landing page and recognition workspace with a shared visual design.

The current application does not implement webcam streaming, prediction history, or running totals.

## Model and methodology

The notebook builds a five-class image classifier on **MobileNetV2** with ImageNet pretrained weights and `include_top=False`. It initially freezes the MobileNetV2 backbone and trains a classification head consisting of global average pooling, dropout (0.3), and a five-unit softmax output. The initial stage uses Adam with a learning rate of 0.001 and sparse categorical cross-entropy. Early stopping monitors validation loss (patience 4, restoring the best weights), and a reduce-on-plateau callback lowers the learning rate when validation loss stops improving.

For fine-tuning, the notebook makes the backbone trainable, keeps all but its last 30 layers frozen, and keeps batch-normalization layers frozen. It recompiles with Adam at a learning rate of 0.00001 and continues training with the same loss and accuracy metric.

Images are resized to **224 × 224 RGB**. The notebook embeds `mobilenet_v2.preprocess_input` in the model graph. At inference, `app/inference.py` converts the uploaded image to RGB, resizes it to 224 × 224, and supplies float32 pixel values in the 0–255 range; it does not apply MobileNetV2 preprocessing a second time.

## Dataset

The notebook validates 2,069 banknote images across five classes and creates stratified training, validation, and test splits. Coin classes in the source archive are excluded: only the five banknote class folders are selected for classification.

| Dataset split | Images |
| --- | ---: |
| Training | 1,448 |
| Validation | 310 |
| Testing | 311 |
| **Total** | **2,069** |

The verified overall class counts are:

| Denomination | Images |
| --- | ---: |
| 1 JOD | 425 |
| 5 JOD | 419 |
| 10 JOD | 419 |
| 20 JOD | 397 |
| 50 JOD | 409 |

The source dataset itself is not included in this repository. The notebook expects its dataset archive in the configured Google Drive project directory.

## Model evaluation

The held-out test set contains 311 images. The notebook and `evaluation/evaluation_results.json` report **94.53% test accuracy**, **0.1277 test loss**, and **294 correct predictions out of 311**. These figures describe test-set performance; they are not training accuracy or validation accuracy.

| Denomination | Precision | Recall | F1-score |
| --- | ---: | ---: | ---: |
| 1 JOD | 1.0000 | 0.9375 | 0.9677 |
| 5 JOD | 0.9683 | 0.9683 | 0.9683 |
| 10 JOD | 0.9365 | 0.9365 | 0.9365 |
| 20 JOD | 0.9153 | 0.9153 | 0.9153 |
| 50 JOD | 0.9091 | 0.9677 | 0.9375 |
| **Macro average** | **0.9458** | **0.9451** | **0.9451** |
| **Weighted average** | **0.9465** | **0.9453** | **0.9455** |

The confusion matrix uses actual classes as rows and predicted classes as columns, ordered 1, 5, 10, 20, and 50 JOD. Its diagonal entries sum to 294 correct predictions. The repository includes the matrix and the training/validation accuracy and loss plots:

- [Confusion matrix](evaluation/confusion_matrix.png)
- [Training and validation accuracy](evaluation/training_accuracy.png)
- [Training and validation loss](evaluation/training_loss.png)

## Application architecture

- [`app/app.py`](app/app.py) builds the Gradio landing page and upload workspace, receives uploaded PIL images, calls the predictor, and renders the denomination, confidence, or an error message. When launched directly, it initializes the predictor before serving the interface.
- [`app/inference.py`](app/inference.py) resolves the model and label paths relative to the repository, loads and validates the Keras model and five-label mapping, prepares 224 × 224 RGB input, and validates the probabilities returned by inference. `get_predictor()` caches a single predictor instance per process.
- [`models/currency_model.keras`](models/currency_model.keras) is the trained Keras model. The inference module converts it in memory to a **float32, non-quantized TensorFlow Lite model** and initializes a CPU interpreter with XNNPACK. Conversion and interpreter setup happen during predictor initialization; the saved Keras model is not rewritten.
- [`models/class_labels.json`](models/class_labels.json) maps output indices `0`–`4` to `1JD`, `5JD`, `10JD`, `20JD`, and `50JD` respectively.

The implementation configures a CPU TensorFlow Lite interpreter; GPU inference is not claimed.

## Installation and execution

The following PowerShell commands use Python 3.14, which is the version used with the project's verified local environment:

```powershell
git clone --branch finaledits https://github.com/layanabusal/Currency-AI-Jordan.git
cd Currency-AI-Jordan
py -3.14 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python app/app.py
```

The app is configured to serve locally at `127.0.0.1`. Its default artifacts must be present at:

```text
models/currency_model.keras
models/class_labels.json
```

The class-label JSON must contain the five string keys `"0"` through `"4"` and their corresponding labels. Model and label paths are resolved from the repository, so launching from the project root with `python app/app.py` is the documented command.

## Testing

Run the automated suite from the repository root after installing the requirements:

```powershell
python -m unittest discover -s tests -v
```

The suite currently contains **13 passing tests** (verified with the project-local `.venv`). It covers real model and label initialization, image preparation, probability validation, Keras/TensorFlow Lite output parity on a synthetic image, error handling, upload callback rendering, and the landing CTA target. Synthetic test inputs are technical checks and do not measure banknote-recognition accuracy.

## Repository structure

```text
.
├── app/
│   ├── app.py
│   └── inference.py
├── evaluation/
│   ├── confusion_matrix.png
│   ├── evaluation_results.json
│   ├── training_accuracy.png
│   └── training_loss.png
├── models/
│   ├── class_labels.json
│   └── currency_model.keras
├── notebooks/
│   └── currency_recognition.ipynb
├── report/
│   └── AI_USAGE_LOG.md
├── screenshots/
│   ├── failure_cases/
│   └── successful_predictions/
├── tests/
│   ├── test_app.py
│   └── test_inference.py
├── .gitignore
├── README.md
└── requirements.txt
```

## Limitations and future work

The classifier is trained only for the five Jordanian banknote denominations listed above. Foreign currency, coins, and other non-banknote images are outside its training classes. Because the output layer is a five-class softmax, an unsupported image may still receive a prediction for one of the known classes; the application does not currently provide an out-of-distribution rejection mechanism.

Possible future work includes collecting a broader and more varied banknote dataset, evaluating confidence calibration and out-of-distribution detection, and adding a live-camera workflow. These are potential improvements, not current application features.

## AI usage

[`report/AI_USAGE_LOG.md`](report/AI_USAGE_LOG.md) records AI-assisted development interactions, the files affected, and checks or test outcomes reported during development.
