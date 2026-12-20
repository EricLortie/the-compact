# Pinning & Adoption Guide — The Compact (`v0.10-pre1.0`)

This guide explains how projects pin to a tagged release of
[`EricLortie/the-compact`](https://github.com/EricLortie/the-compact) without
sacrificing commit-level legal self-containment, and documents how **The Liminal**
and **LaborForge** adopt it.

> **Golden rule:** Always vendor full, verbatim copies of `LICENSE` and
> `LICENSE-ADDITIONAL-PERMISSIONS.md` inside each adopting repository at a
> specific tag (`Pinned-Compact: https://github.com/EricLortie/the-compact@v0.10-pre1.0`),
> alongside project-specific `COMMERCIAL_LICENSE.md`, `NOTICE`, and
> `TRADEMARKS.md`. Never replace a repository's `LICENSE` with a bare URL.

---

## 1. Vendoring Checklist for Any Project

1. Choose an immutable tag (currently `v0.10-pre1.0`; `v1.0.0` once IP counsel
   review completes). A repository already pinned to `v0.9-pre1.0` stays on
   those terms until it vendors the newer files.
2. Copy [`LICENSE`](LICENSE) into your repository root as `LICENSE`, replacing
   only the top notice lines (`Copyright`, `Required Notice`, and project URL)
   and keeping `Pinned-Compact: https://github.com/EricLortie/the-compact@v0.10-pre1.0`.
   **Do not alter the Universal Conditions or any text below the
   `PolyForm Small Business License 1.0.0` heading.**
3. Copy [`COMPACT-ADDITIONAL-PERMISSIONS.md`](COMPACT-ADDITIONAL-PERMISSIONS.md)
   into your repository root as `LICENSE-ADDITIONAL-PERMISSIONS.md`, replacing
   the `Required Notice` line and the Licensor name in Section 8(3).
4. Add your own `COMMERCIAL_LICENSE.md`, `NOTICE`, `TRADEMARKS.md`, and (if you
   accept outside pull requests) `CLA.md`.
5. Optionally add [`ROBOTS_AND_SIGNALS.txt`](ROBOTS_AND_SIGNALS.txt) to any
   public website or documentation host.
6. Never retroactively claim to revoke irrevocable grants published on earlier
   commits; switching to The Compact governs the commit that adopts it and all
   subsequent releases.

---

## 2. Adoption Map — The Liminal (`l1m1n4l.xyz`)

| Surface | License Posture | Pinning Details |
|---|---|---|
| **The Liminal Simulation Engine** | **The Compact** (`LICENSE` with the Universal Conditions and Small Business Grant + `LICENSE-ADDITIONAL-PERMISSIONS.md` + `COMMERCIAL_LICENSE.md` + `CLA.md` + `NOTICE` + `TRADEMARKS.md`) | Vendors full files at repository root pinned to `EricLortie/the-compact@v0.10-pre1.0`. Plain-language overview at [`https://l1m1n4l.xyz/license/`](https://l1m1n4l.xyz/license/). |
| **[`EricLortie/liminal-agents`](https://github.com/EricLortie/liminal-agents)** | **`MIT`** (kept intentionally MIT for zero-friction Claude Code, Gemini CLI, and Codex plugin installs) | Carries an explicit boundary notice clarifying that MIT covers the thin read-only plugin wrappers only, while the engine and hosted services follow The Compact and `/terms/`. |
| **[`EricLortie/liminal-blyg`](https://github.com/EricLortie/liminal-blyg)** | `CC BY 4.0` (articles & media) · `CC BY-NC 4.0` (published match ledgers & replays) | Keeps unmodified Creative Commons 4.0 licenses on published copies; embedded engine code stays under The Compact. |

---

## 3. Adoption Map — LaborForge (`EricLortie/laborforge-release`)

- **Prior commits:** Earlier commits of [`EricLortie/laborforge-release`](https://github.com/EricLortie/laborforge-release) shipped verbatim `PolyForm Small Business License 1.0.0` paired with `LICENSE-ADDITIONAL-GRANT.md` (an irrevocable non-commercial public-sector grant excluding three named states). Those irrevocable grants remain valid for the commits on which they were issued.
- **Forward commits pinned to `v0.10-pre1.0`:**
  - Vendors The Compact's `LICENSE` (the Universal Conditions, then the PolyForm Small Business License 1.0.0 text reproduced without change as the Small Business Grant), pinned to `EricLortie/the-compact@v0.10-pre1.0`.
  - Replaces `LICENSE-ADDITIONAL-GRANT.md` prospectively with vendored `LICENSE-ADDITIONAL-PERMISSIONS.md` (adding Grant 1 personal/household/offline use, Grant 2 function-gated schools/universities/libraries/community spaces/open AI safety research, Grant 3 objective scale caps for small civilian jurisdictions, independent-tool clarification, and the express EU Directive 2019/790 Art. 4(3) TDM opt-out).
  - Applies the civilian/non-harm, anti-AI-training, and anti-sponsor-capture Universal Conditions to every licensee, qualifying small businesses included.
  - Adds a concise `COMMERCIAL_LICENSE.md` and preserves LaborForge's unmaintained / as-is posture and non-retroactivity notice in `NOTICE`.
