from io import BytesIO
from unittest import TestCase
from xml.etree import ElementTree

from fastapi.testclient import TestClient
from PIL import Image

from app.main import app


class ImageSizeTests(TestCase):
    client = TestClient(app)
    endpoint = "/api/common-charts/treemap"
    data = {"label": ["A", "B"], "sizes": [1, 2]}

    def test_png_dimensions_are_per_request(self):
        for options, expected in [
            ({"image_width": 402, "image_height": 300}, (402, 300)),
            ({"image_height": 600}, (1600, 600)),
            ({}, (1600, 1600)),
        ]:
            with self.subTest(options=options):
                response = self.client.post(
                    self.endpoint, json={**self.data, "image_format": "png", **options}
                )
                with Image.open(BytesIO(response.content)) as image:
                    self.assertEqual(image.size, expected)

    def test_svg_dimensions(self):
        response = self.client.post(
            self.endpoint, json={**self.data, "image_width": 800, "image_height": 600}
        )
        svg = ElementTree.fromstring(response.content)
        self.assertEqual(svg.get("viewBox"), "0 0 288 216")

    def test_invalid_dimensions(self):
        for options in [{"image_width": 0}, {"image_height": 4097}]:
            with self.subTest(options=options):
                response = self.client.post(self.endpoint, json={**self.data, **options})
                self.assertEqual(response.status_code, 422)
