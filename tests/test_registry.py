import json
from pathlib import Path
import unittest

from registry import qualify, verify

FIXTURE = json.loads(Path("examples/image.json").read_text())
IMAGE = FIXTURE["image"]
MANIFEST = json.dumps(FIXTURE["manifest"]).encode()


class RegistryTests(unittest.TestCase):
    def test_receipt(self):
        ref = qualify(IMAGE, MANIFEST)
        self.assertRegex(ref, r"@sha256:[a-f0-9]{64}$")
        verify(IMAGE, ref, ref, MANIFEST)
        for observed in (IMAGE + ":latest", ref.replace("/api@", "/other@"), ref[:-1]):
            with self.assertRaises(ValueError):
                verify(IMAGE, ref, observed, MANIFEST)
        with self.assertRaises(ValueError):
            verify(IMAGE, ref, ref, MANIFEST + b" ")

    def test_reject_untrusted_targets(self):
        for image in (IMAGE + ":latest", IMAGE + "/../app", "other.invalid/app", "https://" + IMAGE):
            with self.assertRaises(ValueError):
                qualify(image, MANIFEST)
        with self.assertRaises(ValueError):
            qualify(IMAGE, b"{}")
