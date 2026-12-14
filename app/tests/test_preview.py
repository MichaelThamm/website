"""Smoke tests for the dependency-free preview server."""

import re
import subprocess
import sys
import unittest
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import Request, urlopen


ROOT = Path(__file__).resolve().parents[2]


class PreviewTest(unittest.TestCase):
    def check_server(self, *args):
        server = subprocess.Popen(
            [sys.executable, str(ROOT / "serve.py"), "--port", "0", *args],
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
            text=True,
        )
        try:
            announcement = server.stdout.readline()
            match = re.search(r"(?:port |:)(\d+)", announcement)
            self.assertIsNotNone(match, announcement)
            base = f"http://127.0.0.1:{match.group(1)}"
            with urlopen(base + "/?method=emailer.py") as response:
                self.assertEqual(response.status, 200)
                page = response.read().decode("utf-8")
                self.assertIn("Circuits", page)
                for language, level in (("English", "C2"), ("German", "C1"), ("Spanish", "A2")):
                    self.assertIn(f"<span>{language}</span><span class=\"language-level\">{level}</span>", page)
                for group in ("agentic-tools", "systems-tools", "cloud-tools", "infrastructure-tools", "development-tools", "observability-tools"):
                    self.assertIn(f'aria-labelledby="{group}"', page)
                for tool in ("OpenCode", "Oh My Pi", "OpenRouter", "Jev"):
                    self.assertIn(f"<span>{tool}</span>", page)
                self.assertNotIn("OpenCode Go", page)
                self.assertNotIn('class="section-divider"', page)
                self.assertIn('class="roadmap"', page)
                self.assertIn('href="#credentials"', page)
                self.assertIn('href="#path"', page)
                self.assertIn("Software Engineer I", page)
                self.assertIn("AWS Certified Solutions Architect", page)
                self.assertIn('class="icon icon-spark"', page)
                self.assertIn('class="icon icon-arrow"', page)
            with urlopen(base + "/health?probe=1") as response:
                self.assertEqual(response.status, 200)
                self.assertEqual(response.read(), b"OK\n")
                self.assertEqual(response.headers.get_content_type(), "text/plain")
            with urlopen(Request(base + "/health", method="HEAD")) as response:
                self.assertEqual(response.status, 200)
                self.assertEqual(response.headers["Content-Length"], "3")
                self.assertEqual(response.read(), b"")
            with urlopen(base + "/static/style.css") as response:
                self.assertEqual(response.status, 200)
            for path in ("/app.py", "/static/%2e%2e%2fapp.py"):
                with self.assertRaises(HTTPError) as error:
                    urlopen(base + path)
                self.assertEqual(error.exception.code, 404)
                error.exception.close()
            return announcement
        finally:
            server.terminate()
            server.wait(timeout=5)
            server.stdout.close()

    def test_default_listens_on_localhost(self):
        self.assertIn("http://127.0.0.1:", self.check_server())

    def test_all_interfaces_for_vm(self):
        self.assertIn("all IPv4 interfaces", self.check_server("--host", "0.0.0.0"))


if __name__ == "__main__":
    unittest.main()
