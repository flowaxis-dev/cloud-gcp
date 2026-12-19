# Google Artifact Registry digest binding preview

Offline checks for a narrow Google Artifact Registry image path. Hash the original bytes of one OCI manifest, then compare the exact destination and approved digest with a simulated registry readback. These checks cover the reference and digest only. No registry authentication, signature, layer verification, push or deployment is implemented.

From the repository root run

```sh
python -m unittest discover -s tests -v
```

Tests cover immutable references, substitution, changed bytes and invalid paths. See [roadmap](roadmap.md) and [progress](docs/progress.md). No Core route or major release is available.

[Registry reference format](https://cloud.google.com/artifact-registry/docs/docker/names).
