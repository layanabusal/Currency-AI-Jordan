"""Integration checks for the Gradio upload callback."""
from __future__ import annotations

import unittest

from PIL import Image

from app.app import demo, recognize_upload
from app.inference import get_predictor


class UploadCallbackTests(unittest.TestCase):
    def test_upload_callback_displays_the_actual_model_result(self) -> None:
        predictor = get_predictor()
        image = Image.new("RGB", (224, 224), (0, 0, 0))

        actual_result = predictor.predict(image)
        output_html = recognize_upload(image)

        self.assertIn(actual_result.denomination, output_html)
        self.assertIn(f"{actual_result.confidence:.2%}", output_html)
        self.assertIn("trained CurrencyAI model", output_html)

    def test_empty_upload_displays_an_actionable_error(self) -> None:
        output_html = recognize_upload(None)
        self.assertIn("Upload a banknote image", output_html)
        self.assertIn('role="alert"', output_html)

    def test_landing_cta_has_a_rendered_workspace_target(self) -> None:
        config = demo.get_config_file()
        html_values = [
            component.get("props", {}).get("value", "")
            for component in config["components"]
            if component.get("type") == "html"
        ]
        self.assertTrue(any('href="#workspace"' in value for value in html_values))
        self.assertTrue(any('id="workspace"' in value for value in html_values))


if __name__ == "__main__":
    unittest.main()
