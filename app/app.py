"""CurrencyAI's landing page and image-upload recognition workspace."""
from __future__ import annotations

import html
from pathlib import Path

import gradio as gr
from PIL import Image

# Support both direct script execution and package imports.
if __package__:
    from .inference import InferenceError, PredictionResult, get_predictor
else:
    from inference import InferenceError, PredictionResult, get_predictor


CSS = r"""
:root {
  --navy: #090A20;
  --midnight: #17152F;
  --lavender: #A77BD8;
  --magenta: #E77ACB;
  --blue: #526BFF;
  --white: #F8F7FF;
  --muted: #B9B5D2;
}
html { scroll-behavior: smooth; background: var(--navy); }
body, .gradio-container {
  background:
    radial-gradient(ellipse at 50% 5%, rgba(82,107,255,.14), transparent 32rem),
    radial-gradient(ellipse at 12% 38%, rgba(167,123,216,.10), transparent 30rem),
    var(--navy) !important;
  color: var(--white) !important;
  font-family: Inter, "Segoe UI", sans-serif !important;
}
.gradio-container { max-width: 100% !important; padding: 0 !important; }
footer { display: none !important; }
#top-nav {
  width: min(1160px, calc(100% - 48px)); margin: 0 auto; padding: 22px 0;
  display: flex; align-items: center; justify-content: space-between;
}
.wordmark { color: var(--white); text-decoration: none; font-size: 20px; letter-spacing: .12em; font-weight: 600; }
.wordmark span { color: var(--lavender); }
.nav-link { color: #D8D5EA; text-decoration: none; font-size: 13px; letter-spacing: .08em; }
.nav-link:hover { color: var(--white); }
#hero {
  min-height: 690px; position: relative; overflow: hidden; isolation: isolate;
  display: flex; flex-direction: column; align-items: center; justify-content: center;
  text-align: center; padding: 54px 24px 84px;
}
#hero::before {
  content: ""; position: absolute; z-index: -2; width: min(72vw, 900px); aspect-ratio: 1;
  top: 6%; left: 50%; transform: translateX(-50%);
  background: conic-gradient(from 205deg, rgba(82,107,255,.20), rgba(167,123,216,.30), rgba(231,122,203,.22), rgba(82,107,255,.20));
  border-radius: 48% 52% 60% 40% / 42% 44% 56% 58%; filter: blur(46px); opacity: .74;
  animation: drift 16s ease-in-out infinite alternate;
}
#hero::after {
  content: ""; position: absolute; z-index: -1; width: min(50vw, 620px); height: 210px;
  left: 50%; top: 31%; transform: translateX(-50%); border-radius: 50%;
  background: rgba(167,123,216,.22); filter: blur(90px);
}
@keyframes drift {
  from { transform: translateX(-52%) rotate(-8deg) scale(.96); }
  to { transform: translateX(-48%) rotate(8deg) scale(1.06); }
}
.hero-eyebrow, .section-eyebrow {
  color: #C7B1EB; letter-spacing: .2em; text-transform: uppercase; font-size: 11px;
}
.hero-title {
  max-width: 980px; margin: 22px 0 18px; color: var(--white);
  font-size: clamp(46px, 7.4vw, 92px); line-height: 1.02; font-weight: 350;
  letter-spacing: -.055em; text-wrap: balance;
}
.hero-title em {
  color: transparent; background: linear-gradient(100deg, #F8F7FF 10%, #D9B5FF 48%, #F097DA 82%, #8794FF);
  -webkit-background-clip: text; background-clip: text; font-style: normal;
}
.hero-copy { max-width: 620px; color: #C7C4D9; font-size: clamp(15px, 1.8vw, 18px); line-height: 1.75; }
.cta {
  display: inline-flex; align-items: center; gap: 14px; margin-top: 23px;
  padding: 14px 21px; border-radius: 999px; color: white; text-decoration: none;
  background: linear-gradient(112deg, #7659D4, #B369CF 52%, #586BFA);
  box-shadow: 0 12px 42px rgba(124,91,221,.36), inset 0 1px rgba(255,255,255,.28);
  border: 1px solid rgba(255,255,255,.28); transition: transform .22s ease, box-shadow .22s ease;
  font-size: 14px; font-weight: 600;
}
.cta:hover { transform: translateY(-2px); box-shadow: 0 16px 48px rgba(124,91,221,.48); }
.cta-arrow { font-size: 18px; line-height: 1; }
.preview-shell {
  width: min(720px, 92vw); margin: 52px auto 0; padding: 1px; border-radius: 22px;
  background: linear-gradient(120deg, rgba(231,122,203,.45), rgba(255,255,255,.12), rgba(82,107,255,.48));
  box-shadow: 0 30px 100px rgba(2,3,20,.54), 0 0 60px rgba(112,92,225,.12);
  transform: perspective(1200px) rotateX(4deg);
}
.preview-inner {
  min-height: 142px; padding: 25px 30px; border-radius: 21px; text-align: left;
  background: linear-gradient(130deg, rgba(27,25,57,.92), rgba(12,13,37,.88));
  backdrop-filter: blur(24px); display: flex; align-items: center; justify-content: space-between; gap: 20px;
}
.preview-kicker { color: #BFB8DC; font-size: 10px; letter-spacing: .2em; }
.preview-title { margin-top: 8px; color: var(--white); font-size: 20px; font-weight: 450; }
.preview-note { margin-top: 8px; color: #9E9AB6; font-size: 12px; }
.preview-mark {
  width: 98px; height: 74px; flex: 0 0 auto; display: grid; place-items: center;
  border-radius: 16px; color: #E3D8FF; font-size: 21px; font-weight: 500; letter-spacing: .07em;
  border: 1px solid rgba(213,195,255,.30);
  background: radial-gradient(circle at 25% 20%, rgba(231,122,203,.32), transparent 45%),
              linear-gradient(135deg, rgba(82,107,255,.28), rgba(167,123,216,.14));
  box-shadow: inset 0 1px rgba(255,255,255,.18), 0 12px 32px rgba(7,8,27,.32);
}
.preview-status { color: #B9D9D3; font-size: 11px; margin-top: 9px; }
.status-dot { display: inline-block; width: 7px; height: 7px; margin-right: 7px; border-radius: 50%; background: #85D6C0; box-shadow: 0 0 12px #85D6C0; }
#workspace { scroll-margin-top: 24px; }
.workspace-heading { width: min(1120px, calc(100% - 40px)); margin: 24px auto 0; padding: 46px 0 24px; text-align: center; }
.workspace-title { margin: 12px 0 8px; font-size: clamp(29px, 4.6vw, 44px); font-weight: 400; letter-spacing: -.035em; }
.workspace-copy { color: #B9B5D2; line-height: 1.65; }
.glass-panel {
  border: 1px solid rgba(222,216,255,.15) !important; border-radius: 24px !important;
  background:
    linear-gradient(145deg, rgba(255,255,255,.075), rgba(255,255,255,.018) 42%, rgba(115,94,191,.045)),
    rgba(18,17,45,.74) !important;
  box-shadow: 0 24px 80px rgba(0,0,0,.28), inset 0 1px rgba(255,255,255,.06) !important;
  backdrop-filter: blur(24px);
}
#upload-panel, #result-panel { padding: 25px !important; }
.panel-heading { color: var(--white); font-size: 17px; font-weight: 500; margin-bottom: 6px; }
.panel-subheading { color: #AAA7C2; font-size: 12px; line-height: 1.6; margin-bottom: 17px; }
#upload-image, #upload-image > div {
  background: rgba(7,8,28,.46) !important; border-color: rgba(207,199,244,.19) !important;
}
#upload-image { border-radius: 17px !important; min-height: 285px; overflow: hidden; }
#upload-image label, #upload-image .wrap { color: #C7C3D9 !important; }
#recognize-button {
  border: 0 !important; color: white !important; border-radius: 13px !important;
  background: linear-gradient(105deg, #7459D2, #B567CE 55%, #586BFA) !important;
  box-shadow: 0 9px 28px rgba(112,83,218,.25); font-weight: 600 !important;
  min-height: 48px; transition: transform .2s ease, filter .2s ease;
}
#recognize-button:hover { transform: translateY(-1px); filter: brightness(1.12); }
#result-output {
  min-height: 285px; border-radius: 17px; padding: 22px;
  border: 1px solid rgba(207,199,244,.12); background: rgba(8,9,31,.42);
}
.result-empty, .result-error, .result-success {
  min-height: 238px; display: flex; flex-direction: column; justify-content: center; align-items: center; text-align: center;
}
.result-icon {
  width: 52px; height: 52px; border-radius: 16px; margin-bottom: 16px;
  display: grid; place-items: center; color: #D9C8FF; font-size: 21px;
  background: linear-gradient(140deg, rgba(167,123,216,.19), rgba(82,107,255,.16));
  border: 1px solid rgba(218,205,255,.18);
}
.result-label { color: #B9B5D2; font-size: 12px; letter-spacing: .12em; text-transform: uppercase; }
.result-denomination {
  margin-top: 9px; color: var(--white); font-size: clamp(42px, 6vw, 62px);
  line-height: 1; letter-spacing: -.04em; font-weight: 350;
}
.result-confidence { margin-top: 13px; color: #D8C9F3; font-size: 17px; }
.result-confidence strong { color: #F3B6E3; font-weight: 600; }
.result-error { color: #F4B7C7; font-size: 14px; line-height: 1.65; }
.result-hint { color: #8F8CA7; margin-top: 9px; font-size: 12px; }
.gradio-container .label, .gradio-container label { color: #DAD7E8 !important; }
.gradio-container .wrap, .gradio-container input, .gradio-container textarea {
  color: var(--white) !important;
}
.gradio-container button.secondary {
  background: rgba(255,255,255,.055) !important;
  border: 1px solid rgba(224,219,255,.13) !important; color: #E3DFF2 !important;
}
#footnote { text-align: center; margin: 26px auto 0; color: #86839D; font-size: 11px; line-height: 1.6; }
@media (max-width: 700px) {
  #top-nav { width: calc(100% - 34px); padding: 17px 0; }
  #hero { min-height: 670px; padding: 45px 18px 62px; }
  #hero::before { width: 130vw; top: 12%; }
  .hero-title { font-size: clamp(44px, 12vw, 68px); }
  .hero-copy { max-width: 440px; }
  .preview-shell { margin-top: 42px; }
  .preview-inner { padding: 21px 19px; min-height: 126px; }
  .preview-mark { width: 74px; height: 60px; font-size: 17px; }
  #workspace { scroll-margin-top: 16px; }
  .workspace-heading { width: calc(100% - 26px); margin-top: 18px; padding-top: 30px; }
  #upload-panel, #result-panel { padding: 18px !important; }
  #upload-image, #result-output { min-height: 235px; }
  .result-empty, .result-error, .result-success { min-height: 190px; }
}
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after { scroll-behavior: auto !important; animation-duration: .01ms !important; transition-duration: .01ms !important; }
}
"""


def _result_html(result: PredictionResult) -> str:
    """Render real predictor output as safe, accessible HTML."""
    denomination = html.escape(result.denomination)
    confidence = f"{result.confidence:.2%}"
    return f"""
    <div class="result-success" role="status" aria-live="polite">
      <div class="result-icon" aria-hidden="true">✦</div>
      <div class="result-label">Recognised denomination</div>
      <div class="result-denomination">{denomination}</div>
      <div class="result-confidence">Confidence <strong>{confidence}</strong></div>
      <div class="result-hint">Prediction from the trained CurrencyAI model</div>
    </div>
    """


def _error_html(message: str) -> str:
    """Render an escaped input or inference error."""
    return f"""
    <div class="result-error" role="alert" aria-live="assertive">
      <div class="result-icon" aria-hidden="true">!</div>
      <div>{html.escape(message)}</div>
      <div class="result-hint">Try a clear, well-lit image of one banknote.</div>
    </div>
    """


def recognize_upload(image: Image.Image | None) -> str:
    """Run the cached trained predictor for an uploaded PIL image."""
    if image is None:
        return _error_html("Upload a banknote image before starting recognition.")
    try:
        prediction = get_predictor().predict(image)
    except InferenceError as exc:
        return _error_html(str(exc))
    except Exception:
        return _error_html("Recognition could not be completed. Please try another image.")
    return _result_html(prediction)


def build_demo() -> gr.Blocks:
    """Build the landing page and image-upload workspace."""
    with gr.Blocks(title="CurrencyAI ? Jordanian Banknote Recognition") as demo:
        gr.HTML(
            """
            <nav id="top-nav" aria-label="Main navigation">
              <a class="wordmark" href="#top">CURRENCY<span>AI</span></a>
              <a class="nav-link" href="#workspace">RECOGNITION STUDIO&nbsp; ↗</a>
            </nav>
            """,
            elem_id="top",
        )
        gr.HTML(
            """
            <section id="hero" aria-labelledby="hero-title">
              <div class="hero-eyebrow">JORDANIAN BANKNOTE RECOGNITION</div>
              <h1 class="hero-title" id="hero-title">Recognise currency.<br><em>With intelligence.</em></h1>
              <p class="hero-copy">An intelligent recognition experience for Jordanian banknotes,
              powered by deep learning.</p>
              <a class="cta" href="#workspace">Start Recognizing <span class="cta-arrow">↘</span></a>
              <div class="preview-shell" aria-label="CurrencyAI upload workspace preview">
                <div class="preview-inner">
                  <div>
                    <div class="preview-kicker">CURRENCYAI · RECOGNITION STUDIO</div>
                    <div class="preview-title">A clearer view of every note.</div>
                    <div class="preview-note">Upload an image to begin a model-powered recognition.</div>
                    <div class="preview-status"><span class="status-dot"></span>Model ready for an image</div>
                  </div>
                  <div class="preview-mark" aria-hidden="true">JOD</div>
                </div>
              </div>
            </section>
            """
        )

        gr.HTML(
            """
            <section id="workspace" class="workspace-heading" tabindex="-1" aria-labelledby="workspace-title">
              <div class="section-eyebrow">THE RECOGNITION WORKSPACE</div>
              <h2 class="workspace-title" id="workspace-title">Identify a Jordanian banknote</h2>
              <div class="workspace-copy">Upload a clear image and let the trained model analyse it.</div>
            </section>
            """
        )
        with gr.Row(equal_height=True):
            with gr.Column(scale=1, elem_id="upload-panel", elem_classes=["glass-panel"]):
                gr.HTML(
                    '<div class="panel-heading">01 · Add an image</div>'
                    '<div class="panel-subheading">JPG, JPEG or PNG · One banknote per image</div>'
                )
                upload = gr.Image(
                    label="Banknote image",
                    type="pil",
                    sources=["upload"],
                    format="png",
                    elem_id="upload-image",
                    height=285,
                )
                recognize = gr.Button(
                    "Recognize banknote",
                    variant="primary",
                    elem_id="recognize-button",
                )
            with gr.Column(scale=1, elem_id="result-panel", elem_classes=["glass-panel"]):
                gr.HTML(
                    '<div class="panel-heading">02 · Recognition result</div>'
                    '<div class="panel-subheading">Prediction and confidence from the trained model</div>'
                )
                result = gr.HTML(
                    '<div class="result-empty" role="status" aria-live="polite">'
                    '<div class="result-icon" aria-hidden="true">✦</div>'
                    '<div class="result-label">Your result will appear here</div>'
                    '<div class="result-hint">Add an image, then start recognition.</div>'
                    '</div>',
                    elem_id="result-output",
                )
        recognize.click(
            fn=recognize_upload,
            inputs=upload,
            outputs=result,
            api_name="recognize_upload",
        )
        gr.HTML(
            '<div id="footnote">Predictions are generated from the saved MobileNetV2 classifier. '
            'Confidence is the model probability for the displayed class.</div>'
        )
    return demo


demo = build_demo()


def launch_app() -> None:
    """Load and convert the model before accepting uploads, outside request latency."""
    get_predictor()
    demo.queue().launch(
        server_name="127.0.0.1",
        inbrowser=False,
        theme=gr.themes.Base(),
        css=CSS,
    )


if __name__ == "__main__":
    launch_app()
