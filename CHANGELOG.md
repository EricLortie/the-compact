# Changelog — The Compact

All published versions of The Compact are tagged immutably with annotated git tags. Earlier adopted editions of any project retain the terms carried in those copies.

## `v1.0.0-rc1` — Unreleased Draft Candidate

- **Status:** Release candidate pending owner and Canadian IP counsel review (see `COUNSEL_REVIEW_CHECKLIST.md`); not yet tagged.
- **SPDX identifier:** `LicenseRef-Commons-Compact-1.0.0-rc1` (will become `LicenseRef-Commons-Compact-1.0.0` on final release).

### Proposed Changes from `v0.11-pre1.0`
- **General-software wording across `LICENSE` and `LICENSE-ADDITIONAL-PERMISSIONS.md`:** Broadened game-specific phrases (*"games, mods and support"*, *"in-game role"*, *"Original gameplay coverage"*) to cover applications, simulations, extensions, tutorials, and demonstrations alongside games and mods.
- **60-day ordinary-hiring transition window (`LICENSE` Small Business Grant):** Previously qualifying commercial groups reaching 100 workers solely through ordinary hiring (not M&A/change of control with a non-qualifying entity, while complying with all Universal Conditions) receive up to 60 days to return below 100 workers, wind down, or sign a separate written agreement.
- **Frontier AI developer clarification (`LICENSE`, Universal Conditions):** Explicitly clarifies that individuals and qualifying small/Grant 2 teams building or fine-tuning small specialized or fully open-weight civilian models without backing from non-qualifying commercial entities, frontier developers, or excluded actors are not treated as frontier AI developers (while Universal Conditions 1–3 continue to bar proprietary/commercial AI training, sponsor capture, and harmful uses at any size).
- **Standalone meta-license (`META-LICENSE.md`):** Separates the copyright/reuse rules for The Compact repository itself (verbatim adoption allowed; no modified "The Compact"; templates/registry/verifier under CC0 1.0) into a dedicated file.
- **32-day first-time good-faith notice/attribution cure for Commons Grants (`LICENSE-ADDITIONAL-PERMISSIONS.md` §8.1):** Extends 32-day notice-and-cure parity to first-time, good-faith notice/attribution omissions in otherwise qualifying Commons Grant distributions, while keeping automatic termination for Universal Condition, Non-Proxy, or audience/scope/scale breaches.

## `v0.11-pre1.0` — 2026-12-20

- **Annotated tag:** `v0.11-pre1.0` (tag object `67faceeb75e53196151be883b71eb46068971c70`)
- **Release commit:** `b3a81ea15220d7dee36e5e12363dea9d7db2acaa`
- **SPDX identifier:** `LicenseRef-Commons-Compact-0.11-pre1`
- **File digests (LF SHA-256):**
  - `LICENSE`: `5da4e0ec104ddfba30142cc5f901a131798464e77df90477bdb8cc6313ffb384`
  - `LICENSE-ADDITIONAL-PERMISSIONS.md`: `260364ec4b506e6b388ba1c3a40de0383ec4860323bd92c9fda1e684e510df03`

### Changes from `v0.9-pre1.0`
- Replaced embedded PolyForm Small Business 1.0.0 text in `LICENSE` with original, self-contained **Common terms** and **Small Business Grant** wording (including first-tax-year cumulative group revenue, annual CPI-U calculation convention, single counting across commonly controlled groups, and 32-day first-notice cure).
- Elevated the three **Universal Conditions** into `LICENSE` so they narrow **all four grants** (Small Business Grant plus Commons Grants 1–3), explicitly requiring frontier AI developers to obtain a separate agreement.
- Clarified **Grant 2 independent third-party safety evaluations** (including lawful access to closed models, open publication, and up to 90 days of confidential remediation reporting).
- Clarified the **in-product AI exception** (AI shipping and running only inside the software or a built mod/game/experience, not offered separately) and inference-only clarification.
- Added **Section 6.3 (Original gameplay coverage)** permitting original commentary, tutorials, and ad-supported streams of authorized gameplay with attribution and participant/third-party rights safeguards.
- Standardized companion filename from `COMPACT-ADDITIONAL-PERMISSIONS.md` to `LICENSE-ADDITIONAL-PERMISSIONS.md` and canonical `Pinned-Compact:` tree URL format.

*(Note: commit `94a0c435c1c9f646541c4144699afdcb0d48900b` was an untagged intermediate `v0.10-pre1.0` commit superseded by `v0.11-pre1.0`; do not pin to `94a0c43`.)*

## `v0.9-pre1.0` — 2026-12-19

- **Annotated tag:** `v0.9-pre1.0` (tag object `fca28f5c7450439af1186d8616308f44615b5dba`)
- **Release commit:** `9e39283f56bc35dd67e2f88d84598cb3a9de8183`
- **Summary:** Initial pre-1.0 working package pairing verbatim PolyForm Small Business License 1.0.0 (`LICENSE`) with `COMPACT-ADDITIONAL-PERMISSIONS.md` (Commons Grants 1–3, Universal Conditions on Grants 1–3, and EU DSM Directive 2019/790 Art. 4(3) TDM opt-out).
