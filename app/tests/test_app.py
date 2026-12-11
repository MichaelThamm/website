"""Smoke tests for the Flask route."""

import importlib.util
import unittest


@unittest.skipUnless(importlib.util.find_spec("flask"), "Flask is not installed")
class AppTest(unittest.TestCase):
    def test_health_get_and_head(self):
        from app.app import app

        with app.test_client() as client:
            response = client.get('/health?probe=1')
            self.assertEqual(response.status_code, 200)
            self.assertEqual(response.data, b'OK\n')
            self.assertEqual(response.mimetype, 'text/plain')
            response = client.head('/health')
            self.assertEqual(response.status_code, 200)
            self.assertEqual(response.headers['Content-Length'], '3')
            self.assertEqual(response.data, b'')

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
