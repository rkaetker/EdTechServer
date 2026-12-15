from datetime import date
import unittest

from app import create_app


class WorksheetTests(unittest.TestCase):
    def setUp(self):
        self.app = create_app()
        self.app.config["TESTING"] = True
        self.client = self.app.test_client()

    def test_worksheet_is_rendered_as_a_standalone_a4_print_page(self):
        response = self.client.get(
            "/courses/arduino-workshop/worksheets/zweite-stunde"
        )

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"LED-Matrix programmieren", response.data)
        self.assertIn(b"Drucken / als PDF speichern", response.data)
        self.assertIn(b"Entwirf ein eigenes 8", response.data)
        self.assertIn(b"css/worksheets/page.css", response.data)
        self.assertNotIn(b"Name:", response.data)
        self.assertNotIn(b"Datum:", response.data)
        self.assertNotIn(b"Yemp EdTech</span>", response.data)
        self.assertNotIn(b"class-layout", response.data)
        self.assertLess(
            response.data.index(b"</section>"),
            response.data.index(b'class="worksheet-footer"'),
        )
        footer_start = response.data.index(b'class="worksheet-footer"')
        self.assertIn(b'class="worksheet-footer-date"', response.data[footer_start:])
        self.assertIn(
            date.today().strftime("%d.%m.%Y").encode(),
            response.data[footer_start:],
        )

    def test_print_styles_keep_elements_together_and_place_footer_at_page_end(self):
        response = self.client.get("/static/css/worksheets/page.css")

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"page-break-inside: avoid", response.data)
        self.assertIn(b"border-top: 1px solid var(--color-border)", response.data)
        self.assertIn(b"text-align: right", response.data)
        self.assertIn(b"min-height: calc(297mm - 28mm)", response.data)
        self.assertNotIn(b"position: fixed", response.data)
        self.assertNotIn(b"background: var(--color-surface-worksheet)", response.data)
        response.close()

    def test_worksheet_route_returns_not_found_for_missing_content(self):
        response = self.client.get(
            "/courses/arduino-workshop/worksheets/not-a-worksheet"
        )

        self.assertEqual(response.status_code, 404)

    def test_worksheet_image_route_serves_course_images(self):
        response = self.client.get(
            "/courses/arduino-workshop/worksheets/images/zweite-stunde/Symbole.png"
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.mimetype, "image/png")
        response.close()

    def test_worksheet_image_route_rejects_paths_outside_course_images(self):
        response = self.client.get(
            "/courses/arduino-workshop/worksheets/images/../../README.md"
        )

        self.assertEqual(response.status_code, 404)


if __name__ == "__main__":
    unittest.main()
