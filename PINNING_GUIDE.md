# Adopting The Compact (`v1.0.0-rc1` — Draft Candidate)

Follow these steps to adopt [The Compact `v1.0.0-rc1`](https://github.com/EricLortie/the-compact/tree/v1.0.0-rc1) prospectively once tagged (for current production adoption, pin [`v0.11-pre1.0`](https://github.com/EricLortie/the-compact/tree/v0.11-pre1.0)).

## 1. Copy the Two License Files Verbatim

Copy `LICENSE` and `LICENSE-ADDITIONAL-PERMISSIONS.md` from [the annotated release `v1.0.0-rc1`](https://github.com/EricLortie/the-compact/tree/v1.0.0-rc1) into the root of your repository **without editing or renaming them** (preserve LF line endings).

Do **not** prepend a copyright header or project preamble to `LICENSE` or `LICENSE-ADDITIONAL-PERMISSIONS.md`; project-specific attribution belongs in `NOTICE`.

Verify your copied files match the published LF SHA-256 digests recorded in the release tag notes.

## 2. Identify Your Project in `NOTICE` and `COMMERCIAL_LICENSE.md`

- Create `NOTICE` from [`templates/NOTICE.template`](templates/NOTICE.template). Identify:
  - A `Required Notice:` attribution line,
  - Project name and URL, covered edition/commit, licensor name, and contact address,
  - Pinned Compact provenance: full release commit SHA, annotated tag object SHA, and both LF SHA-256 digests from the release notes,
  - Third-party components and separately licensed media/records, and
  - Non-retroactivity (earlier published editions retain their own terms).
- Create `COMMERCIAL_LICENSE.md` from [`templates/COMMERCIAL_LICENSE.template.md`](templates/COMMERCIAL_LICENSE.template.md) so non-qualifying organizations know how to request a separate written agreement.

## 3. Declare the SPDX Identifier, Badge & Crawler Signals

- Use `LicenseRef-Commons-Compact-1.0.0-rc1` (accompanied by the full text of both files) in package manifests (`package.json`, `pyproject.toml`, OCI image labels, SBOMs).
- Optional README badge (once tagged):
  ```markdown
  [![License: The Compact v1.0.0-rc1](https://img.shields.io/badge/License-The_Compact_v1.0.0--rc1-2b6cb0.svg)](https://github.com/EricLortie/the-compact/tree/v1.0.0-rc1)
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
- For meta-license rules governing reuse of this license text, see [META-LICENSE.md](META-LICENSE.md).
