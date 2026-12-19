"""Offline, digest-only Artifact Registry reference checks for a narrow preview profile."""
from hashlib import sha256
import json
import re

IMAGE = re.compile(r"[a-z][a-z0-9-]+-docker\.pkg\.dev/[a-z][a-z0-9-]{4,28}[a-z0-9]/[a-z][a-z0-9-]+(/[a-z0-9]+(?:[._-][a-z0-9]+)*)+")


def qualify(image, manifest):
    if not IMAGE.fullmatch(image) or not 0 < len(manifest) <= 1024 * 1024:
        raise ValueError("invalid destination or manifest size")
    document = json.loads(manifest)
    if (document.get("schemaVersion") != 2
            or document.get("mediaType") != "application/vnd.oci.image.manifest.v1+json"):
        raise ValueError("expected a single OCI image manifest")
    return image + "@sha256:" + sha256(manifest).hexdigest()


def verify(expected_image, approved, observed, manifest):
    if approved != observed or qualify(expected_image, manifest) != approved:
        raise ValueError("registry, repository or digest mismatch")
