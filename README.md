# The Compact · `v1.0.0-rc1` (Release Candidate — Draft)

**The Compact** is a **source-available** software license built for independent builders, small businesses and worker cooperatives, educators, cultural and community spaces, independent civilian AI safety researchers, and small civilian public bodies. It is **not** OSI-approved open source and must not be described as open source.

> **Release candidate (not yet tagged):** `v1.0.0-rc1` is a draft release candidate pending owner and Canadian IP counsel review (see [COUNSEL_REVIEW_CHECKLIST.md](COUNSEL_REVIEW_CHECKLIST.md)). **Do not pin production editions to `v1.0.0-rc1` yet**; active editions should pin [`v0.11-pre1.0`](https://github.com/EricLortie/the-compact/tree/v0.11-pre1.0) until `v1.0.0` is tagged. **If any summary below differs from [LICENSE](LICENSE) or [LICENSE-ADDITIONAL-PERMISSIONS.md](LICENSE-ADDITIONAL-PERMISSIONS.md), those two legal files govern.**

## Read Both Parts Together

1. **[LICENSE](LICENSE)** — Scope and acceptance, common copyright/patent/no-liability terms, the **Small Business Grant**, and the **three Universal Conditions** that narrow all four grants.
2. **[LICENSE-ADDITIONAL-PERMISSIONS.md](LICENSE-ADDITIONAL-PERMISSIONS.md)** — **Commons Grants 1–3**, creator/local-venue/independent-tool clarifications, original coverage/tutorials/demonstrations (§6.3), express **EU Directive 2019/790 Art. 4(3) TDM opt-out** (§7), and termination/good-faith notice cure/severability (§8).

## At a Glance — Which Grant Applies?

Every grant requires continuous compliance with the **three Universal Conditions** in `LICENSE`:

1. **Strictly Civilian & Non-Harm Use** (real-world military, defense, intelligence, policing, weapons, autonomous targeting, mass surveillance, and offensive cyber operations are excluded; fictional/in-game depictions are permitted).
2. **No Commercial, Frontier, or Sponsor-Directed AI Model Training or Benchmarking** — even if outputs are published openly. *(Permits in-product AI not offered separately, and independent open-publication Grant 2 safety evaluations of third-party models with up to 90 days of confidential remediation reporting.)*
3. **Anti-Laundering & Anti-Sponsor-Capture Bar** (unrestricted, open-publication public-interest grants from civilian science/arts/safety bodies are permitted).

**Frontier AI developers** must obtain a separate written agreement before exercising any permission under The Compact.

| Grant | Who qualifies | Key limits |
|---|---|---|
| **Small Business Grant** (`LICENSE`) | Commercial businesses, sole traders, and worker cooperatives (not governments or excluded defense/policing/intelligence/surveillance contractors) | Aggregated under common control: **< 100** workers (employees + contractors; 60-day ordinary-hiring transition window) **and** prior tax year revenue **< USD 1,000,000** (2019 dollars, BLS CPI-U adjusted). 32-day first-notice cure. |
| **Grant 1 — Personal** (`LICENSE-ADDITIONAL-PERMISSIONS.md` §2) | Natural persons acting solely in a private individual or household capacity | Non-proxy: void if used for, funded/directed by, or delivering outputs/models/datasets/evals to an unlicensed organization or government. |
| **Grant 2 — Education, Culture & Research** (§3) | Accredited civilian K–12/colleges/universities; public libraries, museums, nonprofit arts/makerspaces/in-person community spaces; registered charities, mutual-aid groups, and independent civilian AI safety research groups | Strictly within the qualifying civilian function; free of majority governance/board/funding control by excluded commercial/frontier/defense entities. Excludes military/policing academies and UARCs. |
| **Grant 3 — Small Civilian Government** (§4) | Municipal, regional, Indigenous, provincial/state, or national civilian government bodies for noncommercial public-benefit/civic resilience | All four must hold (no subdivision): **< 500,000** total residents, **< USD 500,000,000** (2026 CPI-U) annual general spending, and **< USD 500,000,000** (2026 CPI-U) controlled SWF/public-enterprise AUM. |

Anything outside these grants requires a separate written agreement from the adopting project's licensor (see the project's `COMMERCIAL_LICENSE.md`).

### What This License Cares About (and Doesn't)

The Compact is drawn to keep large commercial incumbents, frontier AI labs, military/surveillance operations, and sponsor-captured research from freeloading on commons work — **not** to catch independent builders or good-faith commons users on technicalities:

- **Organic small-business growth isn't an ambush:** Crossing 100 workers through ordinary hiring isn't what this license is trying to police. A previously qualifying small business or worker cooperative that reaches 100 workers solely through ordinary hiring (not M&A with a non-qualifying entity, while complying with all Universal Conditions) gets a **60-day transition window** to arrange a commercial agreement, wind down, or come back below the cap.
- **Accidental notice slips aren't a trap:** Paperwork mistakes by teachers, libraries, hobbyists, or small communities aren't what this license cares about punishing. First-time, good-faith omissions of a required notice, license file, or attribution line in an otherwise qualifying Commons Grant distribution carry a **32-day cure period** after written notice — reserving immediate automatic termination for Universal Condition, Non-Proxy, and excluded scale or institutional breaches.
- **Frontier AI lockouts protect small builders:** The frontier-developer bar targets large-scale and externally capitalized general-purpose foundation model developers because of how they operate and what that concentrates — not solo builders or qualifying small/Grant 2 teams tinkering with local, specialized, or fully open-weight civilian models on their own steam (while Universal Conditions 1–3 still lock out commercial/proprietary model training, sponsor capture, and harmful uses at any size).

## Pinned Provenance (`v1.0.0-rc1` — Pending Tag)

| Field | Value |
|---|---|
| Candidate release URL | [`v1.0.0-rc1`](https://github.com/EricLortie/the-compact/tree/v1.0.0-rc1) *(not yet tagged)* |
| Release commit | *recorded upon tagging* |
| Annotated tag object | *recorded upon tagging* |
| SPDX identifier | `LicenseRef-Commons-Compact-1.0.0-rc1` |
| Content-Signal (TDM) | `search=yes, ai-input=yes, ai-train=no` |

## Adopting & Verifying The Compact

- **[PINNING_GUIDE.md](PINNING_GUIDE.md)** — Step-by-step instructions to adopt a pinned release cleanly.
- **[templates/NOTICE.template](templates/NOTICE.template)** & **[templates/COMMERCIAL_LICENSE.template.md](templates/COMMERCIAL_LICENSE.template.md)** — Starter templates for adopting repositories.
- **[ROBOTS_AND_SIGNALS.txt](ROBOTS_AND_SIGNALS.txt)** — Machine-readable `robots.txt` / EU DSM Art. 4(3) TDM opt-out template.
- **[compact-spec.json](compact-spec.json)** — Machine-readable registry of thresholds, grants, universal conditions, and boundary test fixtures.
- **[scripts/verify_compact.py](scripts/verify_compact.py)** — Zero-dependency verifier for this repository (`--self-check`), adopting repos (`--adopter`), and extracted distribution archives (`--package`).
- **[CHANGELOG.md](CHANGELOG.md)** — Published edition history.

```bash
python scripts/verify_compact.py --self-check
python scripts/verify_compact.py --adopter /path/to/your-repo --package /path/to/extracted-release
```

## Reuse of This License Text (Meta-License)

See **[META-LICENSE.md](META-LICENSE.md)** for full terms:

- **Verbatim adoption permitted:** Anyone may copy and distribute `LICENSE` and `LICENSE-ADDITIONAL-PERMISSIONS.md` **verbatim and unmodified** to license their own software (keeping filenames intact, identifying their own licensor in `NOTICE`, and not implying endorsement by Eric Lortie).
- **No modified "The Compact":** Modified or derivative license texts may not be named "The Compact" or carry a `Pinned-Compact:` link to this repository.
- **Templates, registry, and tooling (CC0 1.0):** `templates/`, `ROBOTS_AND_SIGNALS.txt`, `compact-spec.json`, and `scripts/verify_compact.py` are dedicated to the public domain under CC0 1.0.
