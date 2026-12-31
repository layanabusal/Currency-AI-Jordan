# CurrencyAI — Real-Time Jordanian Banknote Recognition

CurrencyAI is a university Pattern Recognition final project to build a web application that recognises five Jordanian banknote denominations from a live webcam feed or an uploaded image.

**Target denominations:** 1 JOD, 5 JOD, 10 JOD, 20 JOD, and 50 JOD.

The repository is being initialised. Model training, application behaviour, dataset preparation, and evaluation will be added in later project stages. No trained model or performance results are included yet.

## Objectives

- Train an image classifier for the five listed JOD denominations.
- Use MobileNetV2 transfer learning with TensorFlow/Keras.
- Develop and evaluate the model in Google Colab.
- Provide an interactive Gradio interface for webcam and image-based predictions.
- Record evaluation results and representative successes and failure cases.

## Planned architecture

1. Prepare and split a labelled banknote image dataset for the five denominations.
2. Fine-tune a MobileNetV2 image classifier in the Colab notebook.
3. Evaluate the model on held-out data and document its performance.
4. Load the exported model in the Gradio application for webcam or uploaded-image inference.

The dataset source, collection process, preprocessing details, and final model format will be documented when established. Training code and application logic have not been implemented yet.

## Technology stack

- **Python** for project code
- **TensorFlow/Keras** for model development and inference
- **MobileNetV2** as the planned transfer-learning backbone
- **Google Colab** as the planned training environment
- **Gradio** for the planned interactive web application
- **GitHub** for source control and project documentation

## Repository layout

```text
.
├── app/
│   └── app.py
├── evaluation/
├── models/
├── notebooks/
│   └── currency_recognition.ipynb
├── report/
├── screenshots/
│   ├── failure_cases/
│   └── successful_predictions/
├── .gitignore
├── README.md
└── requirements.txt
```

## Setup

Use Python 3.10 or later. Create and activate a virtual environment, then install the project dependencies:

```bash
python -m venv .venv
```

Activate `.venv` using the command for your operating system, then run:

```bash
python -m pip install -r requirements.txt
```

The notebook is initially empty and the application entry point is a placeholder. There is no runnable recognition workflow yet.

## Evaluation

Results will be added after model training and evaluation. No metrics have been measured yet.

| Metric | Result |
| --- | --- |
| Test accuracy | Not measured |
| Macro precision | Not measured |
| Macro recall | Not measured |
| Macro F1 score | Not measured |

The final evaluation should include per-class results and a confusion matrix so performance across all five denominations can be reviewed.

## Screenshots

Add screenshots of real application predictions to the folders below after the Gradio interface is implemented. Do not add illustrative or fabricated prediction outputs as evaluation evidence.

- `screenshots/successful_predictions/` — examples of correct predictions
- `screenshots/failure_cases/` — examples of incorrect or uncertain predictions

Screenshots: **pending application implementation**.

## Model performance and artifacts

Model architecture and training configuration: **planned; details pending implementation**.

Trained weights and exported models: **not available yet**. Common Keras model files and checkpoint outputs are excluded from Git; add instructions for obtaining or producing the final artifact when the training workflow is established.

## Project status

| Component | Status |
| --- | --- |
| Repository structure and project documentation | Initialised |
| Dataset preparation | Pending |
| MobileNetV2 training notebook | Pending |
| Model evaluation | Pending |
| Gradio webcam application | Pending |
| Final report and screenshots | Pending |

## License

No license has been selected yet.
