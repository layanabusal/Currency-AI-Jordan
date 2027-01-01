# CurrencyAI AI Usage Log

## A. Project and AI Usage Overview

| Item | Record |
|---|---|
| Project | CurrencyAI — Jordanian banknote recognition |
| Objective | Develop a Gradio application that uses the project's trained MobileNetV2 classifier to recognise five Jordanian banknote denominations. |
| Development phase | Initial repository inspection and architecture planning. |
| AI tools used | Codex (version not available in this interaction). |
| Purpose | Inspect repository state and requirements, propose an application architecture, and maintain this transparent development record. |
| Workflow | The developer supplies the project specification; Codex inspects the workspace and proposes or implements scoped changes; the developer reviews changes and requests corrections; verification is recorded only when it has actually occurred. |

This log records AI-proposed and AI-implemented work separately from developer review. No implementation or verification is implied unless an entry says so.

## B. AI Interaction Register

### AI-001 — Initial specification and inspection

| Field | Record |
|---|---|
| Interaction ID | AI-001 |
| Date | 2027-01-01 (UTC; interaction time 10:51 UTC) |
| AI tool | Codex; version unavailable |
| Purpose | Inspect the repository, identify available model artifacts and dependencies, propose an architecture and webcam approach, and establish this log before application implementation. |
| Prompt | **Summary of the actual user-provided prompt:** the pasted “CurrencyAI — Master Application Development Specification” describes a Jordanian banknote recognition application using a fine-tuned MobileNetV2 model and Gradio, sets a midnight liquid-glass visual direction, lists upload, webcam, confidence, history and running-total features, requires ongoing AI-use documentation, and gives the current task as inspection only. It explicitly requests no application or training-file changes and asks for the first log entry, repository assessment, architecture proposal, webcam design without an application time limit, and implementation risks. Full prompt supplied in the conversation as `Pasted text.txt`; this summary is identified as a summary, not a verbatim transcript. |
| AI output | Inspected the current branch and tracked project files; read the README, requirements, placeholder application and notebook source; checked the active Python environment for dependency availability; identified absent model artifacts; and prepared the assessment and implementation proposal for the developer. |
| Files affected | Created `report/AI_USAGE_LOG.md` only. No application or training files were modified. |
| Developer action | The developer requested an inspection-only first task and has not yet reviewed or approved application implementation. |
| Verification | The log file was created. No application functionality or model inference was tested. |
| Status | Inspection completed; initial log entry implemented. Application implementation awaits explicit developer approval. |

## C. Implementation Activities

No application implementation activities have been completed yet. Record each activity here only after it occurs:

1. Repository inspection and architecture planning — completed for the initial inspection; details are in AI-001 and the accompanying repository assessment.
2. Model integration — not started.
3. Image preprocessing and inference — not started.
4. Image-upload implementation — not started.
5. Live-camera implementation — not started.
6. User-interface development — not started.
7. Recognition confidence display — not started.
8. Running total and recognition history — not started.
9. Error handling — not started.
10. Responsive design and refinement — not started.

## D. Human Review and Validation

The initial inspection and this log entry have not yet received developer review. No application implementation has been submitted for review, and no application tests have been run. Update this section as the developer reviews and validates each significant implementation.

## E. Final AI Contribution Summary

Development is in progress. A final contribution summary will be added after implementation and review. At this stage, Codex has performed repository inspection and created this initial log entry. No model integration or application feature is claimed as complete.

### AI-002 — Uploaded model artifact inspection

| Field | Record |
|---|---|
| Interaction ID | AI-002 |
| Date | 2027-01-01 |
| AI tool | Codex; version unavailable |
| Purpose | Check the uploaded model and class-label artifacts, inspect the serialized model input/output and preprocessing graph, and determine whether this environment can load the model. |
| Prompt | **Summary of the actual user-provided prompt:** verify that `models/currency_model.keras` exists and is approximately 20.79 MB; verify `models/class_labels.json` has the correct five-class mapping; check model load compatibility, 224×224 RGB input, five output probabilities, and embedded MobileNetV2 preprocessing. Do not alter model/training files or start app implementation; append only checks actually performed and outcomes to this log. |
| AI output | Confirmed the model file is 21,796,827 bytes (20.79 MiB), and read the JSON mapping `0: 1JD`, `1: 5JD`, `2: 10JD`, `3: 20JD`, `4: 50JD`. Inspected the `.keras` ZIP configuration: it declares float32 input `[null, 224, 224, 3]`; its final Dense layer has five units and softmax activation; and the graph contains `true_divide` by 127.5 followed by `subtract` 1.0 before MobileNetV2, matching the notebook's embedded `preprocess_input` transform. Did not execute model loading or inference. |
| Files affected | Updated `report/AI_USAGE_LOG.md` only. Model and training files were read but not modified. |
| Developer action | The developer requested verification only; application implementation was not started. |
| Verification | File existence, byte size, JSON contents, Keras archive members, and serialized graph configuration were inspected. A `tf.keras.models.load_model` call and a prediction run could not be performed: TensorFlow is not installed. The active interpreter is Python 3.14; Keras 3.16.0, NumPy 2.5.5, and h5py 3.15.1 are installed, but standalone Keras is not a substitute for TensorFlow when loading this model. |
| Status | Artifact metadata and serialized configuration checked; runtime loading and probability values remain unverified due to missing TensorFlow/runtime compatibility. |

## Follow-up verification notes

The current environment does not provide a compatible TensorFlow installation, so the model-load and live output checks remain pending. The official TensorFlow installation page currently lists Python 3.9–3.12 in its supported-system guidance; this workspace exposes Python 3.14 only. A Python 3.10–3.12 environment with a TensorFlow release compatible with the model's Keras serialization is needed to complete runtime loading and prediction verification. Source: [TensorFlow pip installation guide](https://www.tensorflow.org/install/pip).

Additional AI-002 artifact check: the `.keras` archive metadata reports `keras_version` 3.15.1. This records the archive's serialization metadata only; it does not establish TensorFlow load compatibility.

### AI-003 — Repository switch and read-only verification

| Field | Record |
|---|---|
| Interaction ID | AI-003 |
| Date | 2027-01-01 |
| AI tool | Codex; version unavailable |
| Purpose | Verify the active CurrencyAI workspace identity, required project files, and serialized model metadata after the developer reported a repository switch. |
| Prompt | **Summary of the actual user-provided prompt:** perform read-only identity checks (absolute working directory, Git root, remotes, branch, expected GitHub remote), verify five named project files and sizes, verify label/input/output/preprocessing metadata without claiming runtime inference, append this interaction to the existing log, and make no code, model, notebook, install, commit, or push changes. |
| AI output | The active directory is `C:\Users\lulua\Currency-AI-Jordan`; `git rev-parse --show-toplevel` reports `C:/Users/lulua/Currency-AI-Jordan`; branch is `app-development`. `git remote -v` reports `origin https://github.com/layanabusal/Rock-Paper-Scissors-Recognition.git` for fetch and push, which does not match the requested `https://github.com/layanabusal/currency-ai-jordan`. All five requested files exist. Their sizes are: model 21,796,827 bytes; labels JSON 85 bytes; notebook 1,135,876 bytes; this log 7,335 bytes before this append; app entry point 75 bytes. The mapping is `0: 1JD`, `1: 5JD`, `2: 10JD`, `3: 20JD`, `4: 50JD`; serialized input is float32 `[null, 224, 224, 3]`; final Dense config is five units with softmax; serialized graph includes division by 127.5 then subtraction by 1.0 before MobileNetV2. Runtime model loading and inference were not attempted in this repository check. |
| Files affected | Appended this entry to `report/AI_USAGE_LOG.md` only. |
| Developer action | The developer requested read-only verification and required an append-only log entry. |
| Verification | Git identity, file presence/sizes, JSON mapping, Keras archive metadata, and serialized config were inspected. No runtime load or inference was performed. |
| Status | File and metadata checks completed. Repository remote identity failed because `origin` still points to the Rock-Paper-Scissors repository. Runtime model loading remains pending. |

### AI-004 — Local runtime model smoke test

| Field | Record |
|---|---|
| Interaction ID | AI-004 |
| Date | 2027-01-01 |
| AI tool | Codex; version unavailable |
| Purpose | Inspect available Python runtimes, create an isolated project environment, load the saved model, and run the requested synthetic-input inference smoke test. |
| Prompt | **Summary of the actual user-provided prompt:** inspect Python interpreters and TensorFlow/Keras versions; use a project-local `.venv` only if an available interpreter is supported; install compatible dependencies; load the unchanged model, inspect shapes and five-class probabilities, run inference on a float32 RGB batch of shape `(1, 224, 224, 3)` with pixel values in `[0,255]`, decode using the labels JSON, append actual results to this log, and stop before application implementation. |
| AI output | `py -0p` showed only Python 3.14.0 at `C:\Users\lulua\AppData\Local\Programs\Python\Python314\python.exe`. TensorFlow was absent globally and global Keras was 3.16.0. Created project-local `.venv` and installed TensorFlow 2.22.1 with Keras 3.15.1. Pip initially selected NumPy 2.6.0, and TensorFlow import failed with an `np.issubdtype` attribute error. Installed NumPy 2.5.5 only in `.venv`; TensorFlow then imported. `tf.keras.models.load_model('models/currency_model.keras', compile=False)` succeeded. The loaded model reports input `(None, 224, 224, 3)` and output `(None, 5)`; final layer is Dense(5, softmax). Inference on a zero-valued float32 batch shaped `(1, 224, 224, 3)` in range `[0,0]` returned `[0.0011082981, 0.0027977363, 0.9953788519, 0.0003369563, 0.0003781269]`, all finite, with sum `0.9999999404`. Argmax index 2 decodes to `10JD`; this synthetic-input output is only a technical smoke test and has no banknote-recognition meaning. No external preprocessing was applied. |
| Files affected | Created project-local `.venv` and installed dependencies inside it. Appended this record to `report/AI_USAGE_LOG.md`. No application, model, or notebook files were modified. |
| Developer action | The developer authorized isolated runtime verification only; application implementation was not started. |
| Verification | Model load and synthetic inference actually executed successfully after pinning NumPy. Probability shape, finiteness, and sum assertion passed. The initial TensorFlow import failure under NumPy 2.6.0 was resolved inside `.venv` with NumPy 2.5.5. No real banknote image was tested. |
| Status | Runtime model loading and synthetic inference smoke test verified. Real-image behavior and application functionality remain untested/not started. |

Dependency record for AI-004: TensorFlow 2.22.1, Keras 3.15.1, NumPy 2.5.5, h5py 3.15.1; supporting packages were installed transitively into `.venv`. Python 3.14.0 is supported by the selected TensorFlow 2.22.1 Windows wheel. No packages were installed globally.

### AI-005 — Stage 1 standalone inference pipeline

| Field | Record |
|---|---|
| Interaction ID | AI-005 |
| Date | 2027-01-01 |
| AI tool | Codex; version unavailable |
| Purpose | Implement a reusable model inference module and focused tests, without building the Gradio interface. |
| Prompt | **Summary of the actual user-provided prompt:** implement app/inference.py after inspecting the real project files and JSON structure; load the trained model and validated five-label mapping from repository-relative paths; prepare PIL images as 224×224 RGB float32 batches in 0–255 without reapplying embedded MobileNetV2 preprocessing; return the real prediction, raw confidence, and class probabilities; handle image/model/mapping/output errors; create and run focused tests in .venv; ensure .venv is Git-ignored; append actual outcomes and stop before interface work. |
| AI output | Added CurrencyPredictor, typed error classes, PredictionResult, prepare_image, label validation, and cached get_predictor. The actual JSON object uses string keys "0" through "4"; the module validates those exact keys, unique non-empty labels, and agreement between labels and model output width. Image preparation converts PIL input to RGB, resizes to 224×224, converts to float32, clips to 0–255, and adds a batch dimension; no external MobileNetV2 preprocessing is applied. Prediction output is validated for shape (1, 5), finite values, probability range, and sum near one. Updated requirements to include Pillow>=10.0 and numpy<2.6 alongside existing TensorFlow and Gradio constraints after the test environment showed Pillow missing and TensorFlow import failing with NumPy 2.6.0. .gitignore already excludes .venv and was not changed. |
| Files affected | Created app/inference.py and tests/test_inference.py; modified requirements.txt; appended this entry to report/AI_USAGE_LOG.md. .gitignore, model, notebook, and application entry point were not modified. |
| Developer action | The developer authorized Stage 1 inference implementation and focused tests only; interface and camera work were not started. |
| Verification | Ran .venv\Scripts\python.exe -m unittest discover -s tests -v: **9 tests passed**. Coverage includes real model/label initialization, cached predictor identity, RGB conversion/resizing/shape/dtype/range, actual saved-model prediction structure and five finite probabilities summing approximately to one, denomination decoding, invalid and unreadable image errors, missing model and model-loader failures, invalid label mapping, unexpected output shape, and non-finite probabilities. An earlier test attempt failed because the sandbox denied writing to Python's external temporary directory; the tests were revised to use in-memory mocks and existing read-only artifacts, then the final suite passed. |
| Status | Standalone inference pipeline implemented and verified with synthetic technical tests. Synthetic results do not establish real-banknote accuracy. Interface, camera, history, and running-total features remain unimplemented. |

Dependency versions used for the passing suite: Python 3.14.0, TensorFlow 2.22.1, Keras 3.15.1, NumPy 2.5.5, h5py 3.15.1, and Pillow 13.0.0, all application dependencies installed in the project-local .venv where applicable. The first TensorFlow import with NumPy 2.6.0 failed; NumPy was pinned to 2.5.5 in .venv, and the import and tests then succeeded.

### AI-006 — Stage 2 landing page and upload recognition

| Field | Record |
|---|---|
| Interaction ID | AI-006 |
| Date | 2027-01-01 |
| AI tool | Codex; version unavailable |
| Purpose | Build the first polished CurrencyAI landing/workspace interface with trained-model image-upload recognition, then run tests and verify local server startup. |
| Prompt | **Summary of the actual user-provided prompt:** inspect and reuse the Stage 1 inference module; implement a responsive midnight/glass fintech landing page with the requested headline, supporting text, and working CTA; connect JPG/JPEG/PNG uploads to the cached trained predictor and show its true denomination/confidence or a clear error; pin a compatible Gradio version; run all inference tests, add practical upload integration coverage, launch locally, check for an available real banknote image, and log only actual outcomes. Do not change model/training artifacts or implement camera/history/totals. |
| AI output | Built a Gradio Blocks landing page and recognition workspace using deep navy surfaces, purple/lavender/magenta/electric-blue glows, glass panels, responsive CSS, accessible result/error markup, and a same-page Start Recognizing anchor to the workspace. The upload component returns a PIL image and the callback calls the existing cached get_predictor().predict(), rendering the returned label and confidence as a percentage without introducing prediction values. Pinned Gradio 6.34.0 and placed CSS/theme arguments on launch for the Gradio 6 API. |
| Files affected | Modified app/app.py and requirements.txt; created tests/test_app.py; appended this entry to report/AI_USAGE_LOG.md. app/inference.py, models, notebook, and .gitignore were not changed in Stage 2. |
| Developer action | The developer approved Stage 1 and requested Stage 2 interface/upload work only. |
| Verification | Ran .venv Scripts Python unittest discover -s tests -v: **11 tests passed**, including all 9 inference tests and 2 upload callback tests. The callback integration test calls the actual trained predictor on synthetic RGB input and verifies the rendered label and formatted confidence against that returned PredictionResult. Started python app/app.py; an HTTP GET to http://127.0.0.1:7860/ returned **200**, with a 33,393-byte HTML page containing the workspace anchor. The server was stopped after this check. A repository scan found no JPG/JPEG/PNG/WebP/BMP image files outside .venv, so no actual banknote image was available for testing. No browser-based visual review was performed. |
| Status | Landing page, local Gradio startup, and trained-model upload callback verified. Actual banknote image behavior and browser visual rendering remain unverified. Webcam, running total, and recognition history were not implemented. |

Compatibility/debugging record: Gradio 6.34.0 installed in .venv with Python 3.14.0, TensorFlow 2.22.1, Keras 3.15.1, and NumPy 2.5.5. Initial app launch exposed a direct-script import collision; the app now supports both package and direct-script imports. A Gradio warning about moving CSS/theme from Blocks to launch was corrected. An initial upload test spy assertion was corrected to compare rendered output with an actual predictor result. No model or notebook changes were made.

### AI-007 — Fix landing CTA workspace navigation

| Field | Record |
|---|---|
| Interaction ID | AI-007 |
| Date | 2027-01-01 |
| AI tool | Codex; version unavailable |
| Purpose | Investigate and fix the landing CTA click that changed the URL fragment but did not navigate to the recognition workspace. |
| Prompt | **Summary of the actual user-provided prompt:** inspect the existing Gradio layout, make the existing Start Recognizing CTA reach the real upload workspace while preserving its appearance, verify the interaction in an actual browser, add a regression test if practical, update this log, and do not touch model/inference/training or webcam functionality. |
| AI output | Live browser inspection showed the CTA had href="#workspace" but the rendered page had no element with id="workspace"; the Gradio Column elem_id was not present in the rendered DOM. Added the workspace ID to the visible workspace heading section itself and retained the CTA's existing anchor markup and styling. Kept responsive layout by moving the width/margin styling onto the heading section and retaining a scroll margin. Added a regression test that verifies the rendered Gradio configuration contains both the CTA link and matching target. |
| Files affected | Modified app/app.py and tests/test_app.py; appended this entry to report/AI_USAGE_LOG.md. No model, inference module, notebook, requirements, or visual CTA styling was modified. Playwright 1.66.1 was installed only in the ignored project .venv for real-browser verification. |
| Developer action | The developer reported that clicking Start Recognizing did nothing and requested this specific fix. |
| Verification | Reproduced in Chrome before the fix: click changed fragment to #workspace, window.scrollY stayed 0, and the target count was 0. After the fix, launched the current app on 127.0.0.1:7861 because a separate stale listener occupied port 7860. In headless Chrome with Playwright 1.66.1, clicking the same CTA at 1440×900 changed the fragment to #workspace, scrolled from 0 to 817, and placed the target 106.8 px from the viewport top; the workspace heading and recognition button were in view. At 390×844 it scrolled from 0 to 929, placed the target 16 px from the top, and left both heading and button in view. Both browser checks reported zero page errors. Ran .venv Scripts Python unittest discover -s tests -v: **12 tests passed**, including the new rendered-CTA-target regression test. |
| Status | CTA navigation and visible workspace destination verified in Chrome at desktop and mobile viewport sizes. No application/model inference behavior changed. |

### AI-008 — CurrencyAI inference latency investigation and optimization

| Field | Record |
|---|---|
| Interaction ID | AI-008 |
| Date | 2027-01-01 |
| AI tool | Codex; version unavailable |
| Purpose | Profile the upload prediction path, identify the delay, optimize without changing the trained model or reducing image resolution, benchmark repeated predictions, run existing tests, and record actual results. |
| Prompt | **Summary of the actual user-provided prompt:** measure upload/decode, image preparation, model initialization/loading, inference, post-processing, and application response; separate cold start from warm predictions; investigate model reuse, CPU/GPU, conversion overhead, first-call cost, and Gradio queueing; optimize without retraining, editing the saved model, duplicating preprocessing, or compromising accuracy; benchmark at least ten predictions and append actual outcomes. |
| Baseline measurements | On the CPU-only Python 3.14.0 / TensorFlow 2.22.1 / Keras 3.15.1 environment, a cold subprocess measured 16.72 s for TensorFlow/app imports, 6.30 s for Keras model and labels loading, and 19.03 s for the first Keras `predict()` call (25.33 s from after imports through that call). In another ten-call run, Keras `predict()` averaged 10.48 s and peaked at 21.05 s; full `CurrencyPredictor.predict()` averaged 8.25 s and peaked at 20.90 s. A separate warmed-process ten-call run was still variable (18.38 s mean, 21.20 s max). JPEG decoding averaged 13.3 ms and existing image preparation averaged 15.8 ms in the initial profile. `get_predictor()` is `lru_cache(maxsize=1)`; its observed cache state after initialization was one miss and one cached instance. TensorFlow reported no eligible GPU. |
| Bottleneck investigation | The saved model was not repeatedly loaded by the upload callback: `get_predictor()` returns one process-wide instance. JPEG decode and resize/RGB/float32 preparation were small compared with Keras CPU inference. Direct model calls, `predict_on_batch`, and thread-cap/`tf.function` experiments did not improve the slow Keras runtime. The Gradio callback uses the cached predictor and the existing queue; no extra model or image conversions were found. Keras graph execution on CPU was the dominant, highly variable latency. |
| AI output and optimization | Added an in-memory, non-quantized TensorFlow Lite conversion of the already-loaded Keras model and a cached CPU XNNPACK interpreter. Inference now invokes the fixed `(1, 224, 224, 3)` float32 runtime directly, protected by a lock; existing RGB resize and 0–255 input behavior remain. The saved `.keras` model, weights, architecture, labels, resolution, and embedded MobileNetV2 preprocessing were not changed. The application now preloads the cached predictor/runtime before Gradio begins accepting requests, so model load and conversion are startup work rather than upload-response work. No external MobileNetV2 preprocessing is applied. |
| Post-optimization benchmark | In a fresh process, Python/app inference import took 6.59 s and predictor Keras load plus in-memory conversion took 11.03 s. After preload, 12 synthetic 1024×768 RGB predictions measured: first end-to-end preparation + invoke + post-processing 21.2 ms; next 11 mean 17.2 ms and max 19.3 ms; all 12 mean 17.5 ms and max 21.2 ms. Mean image preparation was 8.2 ms and mean output post-processing was 0.017 ms; mean interpreter invocation for the 11 subsequent calls was 9.18 ms (max 11.08 ms). In a separate process, 12 synthetic JPEGs were decoded and sent through the actual `recognize_upload` Gradio callback after predictor preload: decode mean 3.58 ms; first callback 17.7 ms; subsequent 11 callback mean 14.0 ms and max 15.8 ms; all 12 callback mean 14.3 ms and max 17.7 ms. Each callback returned the actual trained model's rendered result. These are local callback timings, not browser/network round-trip timings; they meet the <5 s request-processing target under these local conditions. |
| Files affected | Modified `app/inference.py` (non-quantized TFLite runtime and validation), `app/app.py` (preload predictor before launching queued Gradio app), and `tests/test_inference.py` (float32 Keras/TFLite parity coverage and fake-runtime injection for output error tests); appended this entry to `report/AI_USAGE_LOG.md`. Model files and training notebook were not modified. |
| Verification | Ran `.venv\Scripts\python.exe -m unittest discover -s tests -v`: **13 tests passed**. The parity test compares output probabilities against the saved Keras model for a synthetic image and checks argmax agreement within tolerance. Direct runtime experimentation previously measured maximum absolute Keras/TFLite probability difference of approximately `9.84e-06` on a synthetic input. No real banknote image was used, so these tests make no accuracy claim. The local Gradio upload callback was executed 12 times successfully as reported above. |
| Remaining compatibility note | TensorFlow 2.22.1 currently exposes `tf.lite.Interpreter` but emits a deprecation warning recommending the `ai_edge_litert` package. The runtime worked in the verified `.venv`; migrating to LiteRT or installing another package was not part of this task. Startup remains slower than five seconds because imports and one-time model load/conversion happen before serving, but the upload request itself is below five seconds after the app is ready. |
| Status | CPU request latency target achieved in the measured local environment without model quantization or model-file changes. Cold application startup and browser/network round-trip were not included in the request-time target measurements. |
