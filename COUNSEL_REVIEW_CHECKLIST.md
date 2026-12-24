# Counsel & Owner Review Checklist (`v1.0.0-rc1` → `v1.0.0`)

> **Temporary review file:** Remove or archive this checklist before tagging final `v1.0.0`. It grants no rights and is not part of the license instrument.

This checklist consolidates the open legal and policy decisions to verify with Canadian IP counsel before promoting `v1.0.0-rc1` to immutable tag `v1.0.0`.

## 1. Independence from PolyForm Text (`LICENSE`)
- Confirm that the rewritten **Scope and acceptance**, **Common terms**, and **Small Business Grant** clauses in `LICENSE` (introduced in `v0.11-pre1.0`) are legally independent of PolyForm Small Business License 1.0.0 so they do not implicate PolyForm's no-derivatives license condition.
- Confirm that patent defense, copyright/patent grant breadth, downstream survival, and **No Liability** disclaimers achieve the intended effect under Canadian and major foreign jurisdictions.

## 2. "Frontier AI Developer" Definition (`LICENSE`, Universal Conditions)
- Current wording: *"an organization that develops and offers or commissions the development of a general-purpose foundation model for commercial deployment across unrelated tasks, directly or through an affiliate."*
- Question for counsel: Is this crisp enough to avoid chilling small open-weight / vertical model builders, or should `v1.0.0` add an objective floor (e.g., training compute / commercial scale / revenue) or rely on the commercial-deployment + general-purpose criteria as drafted?

## 3. Private Capacity vs. Professional Affiliation & Compute Sponsorship (`LICENSE` & Grant 1)
- Confirm whether *"Prior employment alone does not disqualify private activity"* plus the Grant 1 Non-Proxy Condition draws a clear line for an individual who works at a large tech company or frontier lab during the day and explores the software privately at home on personal hardware.
- Confirm whether *"Ordinary purchases of generally available services on standard terms do not make the vendor a sponsor"* cleanly distinguishes cloud credits/research grants from commercial sponsorship.

## 4. 60-Day Ordinary-Hiring Transition Window (`LICENSE`, Small Business Grant — New in `v1.0.0-rc1`)
- Review the 60-day transition window for reaching 100 workers solely via ordinary hiring (excluding M&A / change of control with a non-qualifying entity).
- Confirm whether mid-year M&A, spin-outs, or newly independent businesses need any additional language, and whether 60 days (vs. 32 or 90 days) is the preferred window.

## 5. 32-Day Good-Faith Notice Cure for Commons Grants (`LICENSE-ADDITIONAL-PERMISSIONS.md` §8.1 — New in `v1.0.0-rc1`)
- Review the distinction between:
  - **Automatic termination:** breaches of Universal Conditions, Grant 1 Non-Proxy Condition, or Grant 2/3 audience/scope/scale caps; and
  - **32-day first-time written notice cure:** first-time, good-faith omissions of required notices, license files, or attribution lines in an otherwise qualifying distribution.
- Confirm this never creates an argument that an excluded entity can claim a cure period.

## 6. General-Software Broadening (`LICENSE` & `LICENSE-ADDITIONAL-PERMISSIONS.md` §6.3 — New in `v1.0.0-rc1`)
- Confirm that broadening *"games, mods and support"* / *"in-game role"* / *"Original gameplay coverage"* to cover applications, simulations, extensions, tutorials, and demonstrations preserves all intended protections for **The Liminal**, **LaborForge**, and independent third-party adopters without inadvertently opening an AI-product loophole in Universal Condition 2.

## 7. Governing Law, Forum & Contracting Identity
- Decide whether the specimen license text should remain jurisdiction-neutral (omitting a governing-law clause, letting each adopter rely on applicable law or optional terms in `NOTICE` / `COMMERCIAL_LICENSE.md`) or include an optional reference to the licensor's jurisdiction named in `NOTICE`.
- Confirm contracting entity / assignment language (`LICENSE-ADDITIONAL-PERMISSIONS.md` §8.3) for individual pre-incorporation licensors.

## 8. Meta-License for Third-Party Adopters (`README.md`)
- Review the **Reuse of This License Text (Meta-License)** clause in `README.md` (verbatim reuse permitted; modified versions may not be named "The Compact" or carry `Pinned-Compact:` pointing to this repo; templates/spec/verifier under CC0 1.0).
- Confirm whether a standalone `LICENSE-OF-THE-COMPACT.txt` or `META-LICENSE.md` file is preferable before `v1.0.0`.

## Pre-Tagging Gate for Final `v1.0.0`
1. Resolve items 1–8 above and record written owner + counsel sign-off.
2. Remove or archive `COUNSEL_REVIEW_CHECKLIST.md`.
3. Update `v1.0.0-rc1` → `v1.0.0` (`LicenseRef-Commons-Compact-1.0.0`, `"status": "stable"`) across `LICENSE`, `LICENSE-ADDITIONAL-PERMISSIONS.md`, `compact-spec.json`, `README.md`, `PINNING_GUIDE.md`, `ROBOTS_AND_SIGNALS.txt`, `templates/`, and `CHANGELOG.md`.
4. Run `python -B scripts/verify_compact.py --self-check --strict-lf` and `python -B -m unittest discover -s tests -v`.
5. Merge to `main`, create immutable annotated tag `v1.0.0`, publish GitHub Release with exact commit/tag/SHA-256 digests, and migrate adopting repos prospectively (`hovergame`, `laborforge-release`, `laborforge`).
