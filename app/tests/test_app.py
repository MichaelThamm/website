"""Smoke tests for the Flask route."""

import importlib.util
import unittest


@unittest.skipUnless(importlib.util.find_spec("flask"), "Flask is not installed")
class AppTest(unittest.TestCase):
    def test_old_email_query_only_renders_the_page(self):
        from app.app import app

        with app.test_client() as client:
            home = client.get("/")
            old_email_request = client.get("/?method=emailer.py")
            self.assertEqual(home.status_code, 200)
            self.assertEqual(old_email_request.status_code, 200)
            self.assertEqual(old_email_request.data, home.data)


if __name__ == "__main__":
    unittest.main()
