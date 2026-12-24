# Frequently Asked Questions & Common Scenarios (`v0.11-pre1.0`)

> **Plain-English guide:** This page summarizes how [The Compact `v0.11-pre1.0`](https://github.com/EricLortie/the-compact/tree/v0.11-pre1.0) works in practice. It is not legal advice and does not grant or revoke rights. **If anything here differs from [LICENSE](LICENSE) or [LICENSE-ADDITIONAL-PERMISSIONS.md](LICENSE-ADDITIONAL-PERMISSIONS.md), those two legal files govern.**

---

## Why Not Use an Existing License?

Every major software license was built for the enclosure threat of its own era. The Compact fills a gap that neither traditional open-source licenses nor cloud-era source-available licenses address:

| License family | What it protects against | Why The Compact exists instead |
|---|---|---|
| **MIT / BSD / Apache-2.0** | Friction for downstream users. | Allows frontier AI labs, large commercial incumbents, and defense contractors to scrape, run RL rollouts, benchmark, and distill indie work into closed models for free. |
| **GPL / AGPL** | Proprietary binary forks (GPL) and hosted SaaS capture (AGPL). | Copyleft does not clearly reach trained model weights, and running a simulation or agent platform internally to harvest synthetic trajectories isn't "distribution." |
| **BSL / FSL (Fair Source)** | Cloud hyperscalers launching a competing hosted SaaS product (with a 2–4 year sunset to OSS). | Only blocks *competing commercial services* — does not stop frontier AI training/benchmarking or military/surveillance use, and timed sunsets hand older releases to frontier labs automatically. |
| **PolyForm Small Business** | Large commercial companies freeloading on small builders. | Does not bind the Small Business Grant to civilian/AI-training Universal Conditions, does not cover schools/libraries/independent safety researchers/small towns, and forbids modifying its text. |
| **OSI Open Source** | Discrimination by person, group, or field of endeavor (OSD §5–6). | Because The Compact intentionally excludes frontier AI labs, large commercial incumbents, military/surveillance operations, and large governments, **it is explicitly source-available — never called "open source."** |

---

## Common Scenarios — Am I Covered?

| Scenario | Covered? | Why |
|---|---|---|
| **You're an individual or household** running, modding, studying, or hosting the software on a home LAN or air-gapped machine. | **Yes** (Grant 1) | Private personal and household use is free worldwide — as long as you aren't acting as a proxy for, funded by, or delivering outputs/models/datasets to an unlicensed organization. |
| **You work at a frontier AI lab or megacorp**, and you want to explore the software at home on your own time and personal machine. | **Yes** (Grant 1) | Prior or daytime employment alone does not disqualify private activity. Keep it strictly personal — not for your employer, not on employer compute, and not delivering results back to them. |
| **You're a solo dev, small indie studio, or worker cooperative** (< 100 workers and < USD 1M prior-tax-year revenue, 2019 CPI-U adjusted) building and selling a product, game, mod, or support. | **Yes** (Small Business Grant) | Covered as long as the whole commonly controlled group stays below both thresholds and complies with all three Universal Conditions. |
| **Your small studio trains or tunes an in-game bot or opponent** that ships inside your game or mod. | **Yes** (Condition 2 exception) | In-product AI that ships and runs only inside the software (or a mod/game/experience built on it) and is not offered, licensed, or delivered separately as a model, agent, dataset, or benchmark is explicitly permitted. |
| **You call an LLM API** during normal use (e.g., commentary or in-app interaction) or use your own coding assistant / editor. | **Yes** (Conditions + §6.2) | Running a model solely for gameplay/app interaction is not training or benchmarking, and using your own chosen tools is permitted — **without** passing any training or retention rights through to the tool or model vendor. |
| **You're a YouTuber or streamer** recording monetized commentary, tutorials, or gameplay videos. | **Yes** (§6.3) | Original coverage, tutorials, and ad-supported streams of your own authorized gameplay are permitted with credit to the game and licensor (respecting participant consent and third-party music/media rights; paid client production must qualify independently). |
| **You're a public library, museum, school, or nonprofit makerspace** running a workshop or local LAN room — and city/district IT sets up the machines. | **Yes** (Grant 2) | Function-gated educational and cultural spaces qualify, and routine municipal/district/school-board IT provisioning exclusively for that school or library does not void Grant 2. (The rest of the city government gets no rights from it.) |
| **You're an independent university or nonprofit AI safety lab** evaluating a third-party closed model to which you have lawful access. | **Yes** (Grant 2 + Condition 2) | Permitted when your institution controls the research, the model developer does not sponsor/direct it or receive exclusive deliverables, and you publish methods and findings openly (up to **90 days** of confidential remediation reporting before publication is allowed). |
| **Your research lab receives an unrestricted public-interest grant** (e.g., NSERC, CAISI, CIFAR, Canada Council, UK AISI civilian open tracks). | **Yes** (Condition 3) | Unrestricted, open-publication public-interest grants where the funder gets no exclusive rights, private weights, or private trajectories do **not** trigger the anti-laundering bar. |
| **A university lab publishes open code/papers, but also sends private trajectories, weights, or eval suites to a frontier AI sponsor.** | **No** (Condition 2 & 3) | Sponsor-directed AI training/evals and private deliverables for a non-qualifying commercial entity, frontier AI developer, or non-licensed government are excluded — **even if derived outputs are also published openly.** |
| **You're a small town, Indigenous nation, or island municipality** (< 500,000 residents, < USD 500M spending, < USD 500M controlled SWF/enterprise AUM, 2026 CPI-U) using the software for civilian civic resilience. | **Yes** (Grant 3) | Covered for noncommercial civilian public-benefit uses. Routine intergovernmental transfers count only in your own budget, not the donor federal/provincial government's budget. |
| **You're a large city, state/province, or federal agency** (or a single department inside one). | **No** (needs written license) | Departments cannot subdivide from a parent jurisdiction to get under Grant 3's caps. Contact the adopting project's licensor for a public-sector addendum. |
| **You're a defense contractor, military/policing academy, UARC, or intelligence agency** — even running "simulated" scenarios. | **No** (Condition 1) | Real-world military, defense, intelligence, policing, weapons, autonomous targeting, mass surveillance, and offensive cyber uses are excluded across every grant. Fictional/in-game conflict is fine only when it is not used to design, train, test, validate, or operate a real-world prohibited system. |

---

## Live Projects Adopting The Compact

- **The Liminal** — [l1m1n4l.xyz](https://l1m1n4l.xyz) · [Licensing guide](https://l1m1n4l.xyz/license/) — Opt-in physics-bound dream engine and collaborative AI safety research platform.
- **LaborForge** — [github.com/EricLortie/laborforge-release](https://github.com/EricLortie/laborforge-release) — Docker-based, multi-tenant platform for autonomous AI agent ecosystems (source-available demonstration artifact).

Want to adopt The Compact for your own project? Start with [PINNING_GUIDE.md](PINNING_GUIDE.md).
