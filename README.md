# The Compact (`v0.9-pre1.0`)

[![Status: Pre-1.0 Draft](https://img.shields.io/badge/Status-Pre--1.0%20Working%20Compact-amber.svg)](#pre-10-status-and-legal-disclaimer)
[![Base License: PolyForm Small Business 1.0.0](https://img.shields.io/badge/Base-PolyForm%20Small%20Business%201.0.0-blue.svg)](LICENSE)
[![Source-Available · Not OSI Open Source](https://img.shields.io/badge/Type-Source--Available%20(Not%20OSI)-slate.svg)](#important-notes)

**Source-available terms built on verbatim `PolyForm-Small-Business-1.0.0` plus narrow Commons Additional Permissions — free for individuals, small businesses and worker cooperatives, schools, universities, public libraries, in-person community spaces, independent open-publication AI safety researchers, and small civilian communities; prior written permission required for frontier AI labs, megacorps, defense/surveillance agencies, and large states.**

---

## Why This Exists

Permissive licenses such as MIT were designed for a software commons of roughly symmetric peers. In an era where frontier AI labs, hyperscale cloud vendors, commercial RL data foundries, and state defense/surveillance apparatuses harvest every public repository while locking down their own capabilities and public AI R&D, ordinary builders face a false choice:

1. **Give everything away under MIT/Apache** so trillion-dollar labs and surveillance contractors extract maximum commercial and strategic value for free; or
2. **Draft ad-hoc single-company exclusions** (such as `MITNC-1.0`, which grants MIT to everyone *except* one named vendor) — which hand everything free to every *other* frontier lab, defense prime, and data foundry, age poorly the moment another vendor shifts policy, and create needless friction for independent developers using everyday coding tools.

**The Compact** takes a principled, vendor-neutral approach:

- **Lawyer-drafted bedrock:** The base instrument is **100% verbatim [`PolyForm Small Business License 1.0.0`](https://polyformproject.org/licenses/small-business/1.0.0)** — widely understood by corporate counsel and backed by clean control-aggregation definitions and a 32-day first-time cure clause.
- **Explicit Commons Grants (`COMPACT-ADDITIONAL-PERMISSIONS.md`):** Re-admits individuals (non-proxy), function-gated schools/universities/public libraries/in-person community spaces/independent open-publication civilian AI safety researchers, and small civilian local, Indigenous, and island jurisdictions using objective, CPI-adjusted scale bounds rather than country blacklists or single-company grudges.
- **Hard anti-capture & TDM boundary:** Pairs cumulative civilian/non-harm, anti-proprietary-AI-training/benchmarking, and anti-sponsor-laundering guardrails with an express **EU Directive 2019/790 Article 4(3)** text-and-data-mining (TDM) reservation of rights — while explicitly confirming that independent qualifying users choosing their own tools do not convey any training or evaluation rights to their tool vendors.

---

## Who Gets What (At a Glance)

| Actor / Context | Free Under Public Terms? | Governing Instrument | Notes / Next Step |
|---|---|---|---|
| **Individual / Hobbyist / Offline Personal Node** | **Yes** | `COMPACT-ADDITIONAL-PERMISSIONS.md` (Grant 1) | Strictly private/household; void if acting as a proxy for an unlicensed organization. |
| **Indie Studio / Small Business / Worker Co-op** (`<100` workers & `<$1M` USD 2019 CPI prior-tax-year revenue) | **Yes (commercial included)** | `LICENSE` (`PolyForm-Small-Business-1.0.0`) | Counts parent companies and commonly controlled affiliates together. Covers qualifying small businesses running the software alone. |
| **Schools, Universities, Public Libraries, Museums, Makerspaces & Nonprofit In-Person Spaces** | **Yes (by function)** | `COMPACT-ADDITIONAL-PERMISSIONS.md` (Grant 2) | Applies even inside a large city or province, strictly for education, public culture, local rooms, or open-publication research. Excludes defense/policing academies, UARCs, and parent city/state executive agencies. |
| **Independent Civilian AI Safety Researchers** | **Yes (open publication)** | `COMPACT-ADDITIONAL-PERMISSIONS.md` (Grant 2) | Open-publication research on non-proprietary models only; no sponsor capture or private deliverables. |
| **Small Civilian Town, County, Indigenous Nation or Small Island State** (`<500,000` total residents & `<$500M` USD 2026 CPI annual general spending & `<$500M` USD 2026 CPI controlled SWF/enterprise AUM) | **Yes (civilian resilience)** | `COMPACT-ADDITIONAL-PERMISSIONS.md` (Grant 3) | Strictly civilian, non-military, non-policing, non-surveillance; no agency subdivision; aggregated with controlled funds. |
| **Frontier AI Labs & Large Commercial Enterprises** (`>=100` workers or `>=CPI($1M 2019)` revenue; or any commercial/proprietary/sponsor-directed AI training, RL, distillation, or benchmarking under Grants 1–3) | **No — Permission + Fee** | Project `COMMERCIAL_LICENSE.md` | Vendor-neutral: covers Anthropic, OpenAI, Google, Meta, xAI, commercial data foundries, and large enterprises equally. |
| **Sponsored University / Civic Proxy for an Unlicensed Corp or State** | **No — Blocked** | Anti-Laundering Bar (§5(3)) | Cannot funnel private weights, trajectories, benchmarks, or deliverables through an academic or civic partner. |
| **Large City, State/Province, or National Government** (at or above any Grant 3 cap) | **No — Permission Required** | Project `COMMERCIAL_LICENSE.md` | Must execute a written license or bilateral public-interest addendum prior to use. |
| **Defense, Military, Policing, Intelligence, or Surveillance Agencies & Primes** | **No — Refusable** | Project `COMMERCIAL_LICENSE.md` | Excluded from all public grants; Licensor retains unconditional discretion to refuse. |

---

## Official Projects Adopting The Compact

- **The Liminal (`l1m1n4l.xyz`)** — Opt-in, physics-bound dream engine & local-first simulation substrate (plain-language explainer at [`https://l1m1n4l.xyz/license/`](https://l1m1n4l.xyz/license/); thin read-only spectator plugins in `EricLortie/liminal-agents` remain `MIT` with an explicit boundary pointer).
- **LaborForge (`EricLortie/laborforge-release`)** — Multi-tenant autonomous agent platform (moving forward releases from its original v0.1 single-file public-sector grant to The Compact; prior commits' irrevocable grants remain untouched per standard copyright non-retroactivity).

See [`PINNING_GUIDE.md`](PINNING_GUIDE.md) for the exact per-repository adoption and migration checklist for both projects.

---

## How to Adopt & Pin The Compact in Your Repo

### Rule 1: Always Vendor Pinned Copies In-Tree (Never Link-Only)

**Do not replace your repository's `LICENSE` file with a bare URL to this repository.** Downstream users, tarballs, and forks must carry the exact legal text that applied to that commit, and future edits to this repository must never retroactively mutate past commits.

1. Pick an immutable tag of this repository (for example `v0.9-pre1.0`, or `v1.0.0` once counsel-reviewed).
2. Copy [`LICENSE`](LICENSE) verbatim into your repository root as `LICENSE`, filling in only the top notice lines (`Copyright`, `Required Notice`, and `Pinned-Compact: https://github.com/EricLortie/the-compact@<tag>`). **Never modify any text below the `PolyForm Small Business License 1.0.0` divider.**
3. Copy [`COMPACT-ADDITIONAL-PERMISSIONS.md`](COMPACT-ADDITIONAL-PERMISSIONS.md) into your repository root as `LICENSE-ADDITIONAL-PERMISSIONS.md`, filling in the licensor name, contact URL, and `Pinned-Compact` tag line.
4. Add your own project-specific `COMMERCIAL_LICENSE.md`, `NOTICE`, `TRADEMARKS.md`, and (if accepting external PRs) `CLA.md`.

### Rule 2: Package Metadata & SPDX

Because The Compact combines `PolyForm-Small-Business-1.0.0` with custom Additional Permissions, it is **source-available, not OSI Open Source**. Use valid package metadata so tooling does not misclassify it:

- **`.csproj` (.NET / C#):**
  ```xml
  <PackageLicenseFile>LICENSE</PackageLicenseFile>
  ```
- **`package.json` (Node / TypeScript):**
  ```json
  "license": "SEE LICENSE IN LICENSE"
  ```
- **`pyproject.toml` (Python, PEP 639):**
  ```toml
  license = "PolyForm-Small-Business-1.0.0 WITH LicenseRef-Commons-Compact-0.9-pre1"
  license-files = ["LICENSE", "LICENSE-ADDITIONAL-PERMISSIONS.md"]
  ```
- **`Cargo.toml` (Rust):**
  ```toml
  license-file = "LICENSE"
  ```
- **OCI / Docker image label:**
  ```dockerfile
  LABEL org.opencontainers.image.licenses="PolyForm-Small-Business-1.0.0"
  ```

### Rule 3: Machine-Readable Web Signals (`robots.txt`)

For documentation sites, web apps, or hosted replays, pair your hosted Terms of Use with [`ROBOTS_AND_SIGNALS.txt`](ROBOTS_AND_SIGNALS.txt):

```text
User-agent: *
Allow: /
Content-Signal: search=yes, ai-input=yes, ai-train=no
```

Search indexing and live read-only agent browsing stay welcome; scraping or bulk harvesting for AI model training, fine-tuning, distillation, RL, or commercial benchmarking is reserved.

---

## Important Notes

- **Source-available, not OSI Open Source or FSF Free Software:** Because scale caps, civilian guardrails, and anti-commercial-training conditions restrict fields of endeavor and entity sizes (OSD §5 / §6), never describe software under The Compact as "open source." GitHub displays it as `Other`.
- **Base license cure vs. Additional Permissions termination:** Verbatim `PolyForm-Small-Business-1.0.0` provides a built-in **32-day notice-and-cure period** for first-time violations of the base small-business license. Additional Permissions (§2–§5) terminate automatically on breach (leaving the base license untouched if the user independently qualifies).
- **Third-party dependencies:** Only apply The Compact to work where you hold copyright or permission to license. Preserve all upstream MIT, Apache-2.0, BSD, ISC, and CC notices on third-party code and assets.
- **No retroactive withdrawal:** Switching a repo to a newer Compact tag governs new commits and releases going forward; it does not revoke prior irrevocable licenses granted on earlier published commits.

## Pre-1.0 Status and Legal Disclaimer

`v0.9-pre1.0` is an active working draft authored by **Eric Lortie** (Nova Scotia, Canada) for **The Liminal** and **LaborForge**. Formal Canadian IP counsel review is scheduled before tagging `v1.0.0`. This repository is provided as-is and is **not legal advice**; consult qualified counsel for your jurisdiction before relying on it for third-party projects.
