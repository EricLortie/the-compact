# Counsel & Owner Review Checklist (`v1.0.0-rc1` → `v1.0.0`)

> **Temporary review file:** Remove or archive this checklist before tagging final `v1.0.0`. It grants no rights and is not part of the license instrument.
>
> **Working posture (owner note for future counsel):** This candidate captures the owner's plain-English intent pre-launch so the repo is clear, legible, and honest for visitors and builders now. When launch funding is available for formal legal review, counsel should tighten any wobbly edges to match the underlying intent below without losing its spirit.

This checklist consolidates the open legal and policy decisions to verify with Canadian IP counsel before promoting `v1.0.0-rc1` to immutable tag `v1.0.0`.

## 1. Independence from PolyForm Text (`LICENSE`)
- Confirm that the rewritten **Scope and acceptance**, **Common terms**, and **Small Business Grant** clauses in `LICENSE` (introduced in `v0.11-pre1.0`) are legally independent of PolyForm Small Business License 1.0.0 so they do not implicate PolyForm's no-derivatives license condition.
- Confirm that patent defense, copyright/patent grant breadth, downstream survival, and **No Liability** disclaimers achieve the intended effect under Canadian and major foreign jurisdictions.

## 2. "Frontier AI Developer" Definition (`LICENSE`, Universal Conditions — Owner Direction Recorded)
- **Owner direction:** Protect independent "small fries" (solo builders, small teams, and Grant 2 researchers tinkering with small specialized or open-weight civilian models without excluded backing) while keeping frontier AI labs and bad actors locked out — because of how frontier AI developers operate and what that concentrates.
- **Counsel check:** Verify the small-builder clarification in `LICENSE` protects independent builders cleanly without letting stealth VC-funded frontier labs or bad actors slip past the frontier bar or Universal Conditions 1–3.

## 3. Private Capacity vs. Professional Affiliation & Compute Sponsorship (`LICENSE` & Grant 1)
- Confirm whether *"Prior employment alone does not disqualify private activity"* plus the Grant 1 Non-Proxy Condition draws a clear line for an individual who works at a large tech company or frontier lab during the day and explores the software privately at home on personal hardware.
- Confirm whether *"Ordinary purchases of generally available services on standard terms do not make the vendor a sponsor"* cleanly distinguishes cloud credits/research grants from commercial sponsorship.

## 4. 60-Day Ordinary-Hiring Transition Window (`LICENSE`, Small Business Grant — Owner-Approved in Principle)
- **Owner direction:** Keep the 60-day transition window and make clear in both the license and docs that ordinary organic growth is not the boundary this license is trying to police.
- **Counsel check:** Confirm the mechanics for ordinary hiring vs. M&A / change of control involving a non-qualifying entity stay tight and don't create unintended loopholes.

## 5. 32-Day Good-Faith Notice Cure for Commons Grants (`LICENSE-ADDITIONAL-PERMISSIONS.md` §8.1 — Owner-Approved in Principle)
- **Owner direction:** Keep the 32-day first-time cure for accidental notice/attribution slips and communicate clearly that paperwork mistakes by good-faith commons users are not what this license cares about punishing.
- **Counsel check:** Review the boundary between automatic termination (Universal Conditions, Grant 1 Non-Proxy Condition, or Grant 2/3 audience/scope/scale caps) and the 32-day cure (first-time good-faith omissions of required notices, license files, or attribution lines) so no excluded entity can claim a cure period.

## 6. General-Software Broadening (`LICENSE` & `LICENSE-ADDITIONAL-PERMISSIONS.md` §6.3 — New in `v1.0.0-rc1`)
- Confirm that broadening *"games, mods and support"* / *"in-game role"* / *"Original gameplay coverage"* to cover applications, simulations, extensions, tutorials, and demonstrations preserves all intended protections for **The Liminal**, **LaborForge**, and independent third-party adopters without inadvertently opening an AI-product loophole in Universal Condition 2.

## 7. Governing Law, Forum & Contracting Identity (Deferred for Now)
- **Owner direction:** Leave governing law omitted from the specimen text for now (keep it jurisdiction-neutral until counsel review).
- **Counsel check:** Confirm whether to keep governing law omitted or add an optional reference to the licensor's jurisdiction in `NOTICE`, and confirm contracting entity / assignment language (`LICENSE-ADDITIONAL-PERMISSIONS.md` §8.3) for individual pre-incorporation licensors.

## 8. Meta-License for Third-Party Adopters (`META-LICENSE.md` — Added)
- Added standalone `META-LICENSE.md` (verbatim reuse permitted; modified versions may not be named "The Compact" or carry `Pinned-Compact:` pointing to this repo; templates/spec/verifier under CC0 1.0).
- **Counsel check:** Review `META-LICENSE.md` wording before tagging `v1.0.0`.

## Pre-Tagging Gate for Final `v1.0.0`
1. Resolve items 1–8 above and record written owner + counsel sign-off.
2. Remove or archive `COUNSEL_REVIEW_CHECKLIST.md`.
3. Update `v1.0.0-rc1` → `v1.0.0` (`LicenseRef-Commons-Compact-1.0.0`, `"status": "stable"`) across `LICENSE`, `LICENSE-ADDITIONAL-PERMISSIONS.md`, `compact-spec.json`, `README.md`, `PINNING_GUIDE.md`, `ROBOTS_AND_SIGNALS.txt`, `templates/`, and `CHANGELOG.md`.
4. Run `python -B scripts/verify_compact.py --self-check --strict-lf` and `python -B -m unittest discover -s tests -v`.
5. Merge to `main`, create immutable annotated tag `v1.0.0`, publish GitHub Release with exact commit/tag/SHA-256 digests, and migrate adopting repos prospectively (`hovergame`, `laborforge-release`, `laborforge`).
