import json
import unittest
from pathlib import Path

from server import PORT, reply


class SiteTest(unittest.TestCase):
    commit = "0123456789abcdef" * 2 + "01234567"

    def test_home(self):
        status, mime, body = reply("/", self.commit)
        self.assertEqual((status, mime), (200, "text/html; charset=utf-8"))
        self.assertIn(b"<h1>fresh-second</h1>", body)

    def test_probe_contract(self):
        registration = json.loads(
            Path(__file__).with_name("k12").joinpath("service.json").read_bytes()
        )
        self.assertEqual(registration["runtime"]["port"], PORT)
        for key, expected in (
            ("path", {"ok": True}),
            ("version_path", {"version": self.commit}),
        ):
            with self.subTest(probe=key):
                status, mime, body = reply(registration["health"][key], self.commit)
                self.assertEqual((status, mime), (200, "application/json"))
                self.assertEqual(json.loads(body), expected)

    def test_unknown_path(self):
        self.assertEqual(reply("/server.py", self.commit)[0], 404)


if __name__ == "__main__":
    unittest.main()
