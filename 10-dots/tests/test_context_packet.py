"""Unit tests for the offline context-packet helper."""
import sys
import tempfile
import unittest
from pathlib import Path

MODULE_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(MODULE_DIR))

from context_packet import build_packet, redact  # noqa: E402


class RedactionTests(unittest.TestCase):
    def test_redacts_api_key_assignment(self):
        cleaned, count = redact("api_key=super-secret-value")
        self.assertEqual(count, 1)
        self.assertIn("[REDACTED]", cleaned)
        self.assertNotIn("super-secret-value", cleaned)

    def test_redacts_github_token_pattern(self):
        token = "ghp_" + "A" *  thirty_chars()
        cleaned, count = redact(f"token: {token}")
        self.assertGreaterEqual(count, 1)
        self.assertNotIn(token, cleaned)

    def test_keeps_normal_project_text(self):
        cleaned, count = redact("PROJECT: Agentic AI for DevOps")
        self.assertEqual(count, 0)
        self.assertEqual(cleaned, "PROJECT: Agentic AI for DevOps")


def thirty_chars():
    return 30


class PacketTests(unittest.TestCase):
    def test_builds_markdown_packet(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            source = root / "brief.txt"
            destination = root / "CONTEXT_PACKET.md"
            source.write_text("PROJECT: Demo\napi_key=hidden-value", encoding="utf-8")

            characters, redactions = build_packet(source, destination)

            packet = destination.read_text(encoding="utf-8")
            self.assertEqual(characters, len("PROJECT: Demo\napi_key=hidden-value"))
            self.assertEqual(redactions, 1)
            self.assertIn("# Repository Context Packet", packet)
            self.assertIn("[REDACTED]", packet)
            self.assertNotIn("hidden-value", packet)


if __name__ == "__main__":
    unittest.main()
