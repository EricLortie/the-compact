# Adopting The Compact (`v0.11-pre1.0`)

Follow these steps to adopt [The Compact `v0.11-pre1.0`](https://github.com/EricLortie/the-compact/tree/v0.11-pre1.0) prospectively for a new project or edition.

## 1. Copy the Two License Files Verbatim

Copy `LICENSE` and `LICENSE-ADDITIONAL-PERMISSIONS.md` from [the annotated release `v0.11-pre1.0`](https://github.com/EricLortie/the-compact/tree/v0.11-pre1.0) into the root of your repository **without editing or renaming them** (preserve LF line endings).

Do **not** prepend a copyright header or project preamble to `LICENSE` or `LICENSE-ADDITIONAL-PERMISSIONS.md`; project-specific attribution belongs in `NOTICE`.

Verify your copied files match the published LF SHA-256 digests:

- `LICENSE`: `5da4e0ec104ddfba30142cc5f901a131798464e77df90477bdb8cc6313ffb384`
- `LICENSE-ADDITIONAL-PERMISSIONS.md`: `260364ec4b506e6b388ba1c3a40de0383ec4860323bd92c9fda1e684e510df03`

## 2. Identify Your Project in `NOTICE` and `COMMERCIAL_LICENSE.md`

- Create `NOTICE` from [`templates/NOTICE.template`](templates/NOTICE.template). Identify:
  - A `Required Notice:` attribution line,
  - Project name and URL, covered edition/commit, licensor name, and contact address,
  - Pinned Compact provenance: release commit `b3a81ea15220d7dee36e5e12363dea9d7db2acaa`, annotated tag object `67faceeb75e53196151be883b71eb46068971c70`, and both LF SHA-256 digests,
  - Third-party components and separately licensed media/records, and
  - Non-retroactivity (earlier published editions retain their own terms).
- Create `COMMERCIAL_LICENSE.md` from [`templates/COMMERCIAL_LICENSE.template.md`](templates/COMMERCIAL_LICENSE.template.md) so non-qualifying organizations know how to request a separate written agreement.

## 3. Declare the SPDX Identifier, Badge & Crawler Signals

- Use `LicenseRef-Commons-Compact-0.11-pre1` (accompanied by the full text of both files) in package manifests (`package.json`, `pyproject.toml`, OCI image labels, SBOMs).
- Optional README badge:
  ```markdown
  [![License: The Compact v0.11-pre1.0](https://img.shields.io/badge/License-The_Compact_v0.11--pre1.0-2b6cb0.svg)](https://github.com/EricLortie/the-compact/tree/v0.11-pre1.0)
  ```
- If your project hosts public web pages or docs, adopt the `Content-Signal: search=yes, ai-input=yes, ai-train=no` header from [`ROBOTS_AND_SIGNALS.txt`](ROBOTS_AND_SIGNALS.txt) in your `robots.txt`.

## 4. Verify Your Repository & Distributed Packages

Ensure build scripts, Dockerfiles, `.dockerignore`, and release archives include `LICENSE`, `LICENSE-ADDITIONAL-PERMISSIONS.md`, `NOTICE`, and `COMMERCIAL_LICENSE.md`. Run the portable verifier against both your repo and an extracted distribution artifact:

```bash
python scripts/verify_compact.py --adopter /path/to/your-repo
python scripts/verify_compact.py --adopter /path/to/your-repo --package /path/to/extracted-release
```

## Immutable Tag & Attribution Rules

- Do **not** move or alter a published release tag.
- Do **not** claim adoption by another project or imply endorsement by the author of The Compact.
- For meta-license rules governing reuse of this license text, see [README.md](README.md#reuse-of-this-license-text-meta-license).
