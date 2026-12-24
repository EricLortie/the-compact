#!/usr/bin/env python3
"""Zero-dependency verifier for The Compact repository, adopting repos, and release packages.

Dedicated to the public domain under CC0 1.0.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys

CANONICAL_REPO = "https://github.com/EricLortie/the-compact"
LEGAL_FILES = ("LICENSE", "LICENSE-ADDITIONAL-PERMISSIONS.md")
PACKAGE_FILES = (*LEGAL_FILES, "NOTICE", "COMMERCIAL_LICENSE.md")
DEFAULT_COMPACT_ROOT = Path(__file__).resolve().parents[1]

_VERSION_RE = re.compile(r"^(?:[0-9]+\.[0-9]+-pre1\.0|[0-9]+\.[0-9]+\.[0-9]+(?:-rc[0-9]+)?)$")
_FIGURE_RE = re.compile(r"^(exact|just_below)_cpi_adjusted_(\d+)_usd_(\d{4})$")


def _lf_bytes(path: Path) -> tuple[bytes, bool]:
    raw = path.read_bytes()
    has_crlf = b"\r\n" in raw
    return raw.replace(b"\r\n", b"\n"), has_crlf


def _sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def expected_spdx(version: str) -> str:
    if "-pre" in version and version.endswith(".0"):
        return "LicenseRef-Commons-Compact-" + version.removesuffix(".0")
    return "LicenseRef-Commons-Compact-" + version


def _resolve_symbolic_amount(value, bound: float) -> float:
    if isinstance(value, (int, float)):
        return float(value)
    match = _FIGURE_RE.match(str(value))
    if match:
        figure = float(match.group(2))
        return figure if match.group(1) == "exact" else figure - 0.01
    if value == "below_cpi_adjusted_threshold":
        return bound * 0.5
    raise ValueError(f"Unsupported symbolic fixture amount: {value!r}")


def evaluate_small_business(spec: dict, inputs: dict) -> bool:
    sb = spec["smallBusinessThresholds"]
    if sb["workers"]["operator"] != "<" or sb["annualRevenue"]["operator"] != "<":
        raise ValueError("smallBusinessThresholds must use strict '<' operators")
    rev_bound = float(sb["annualRevenue"]["exclusiveUpperBoundUsd"])
    workers = inputs["workers"]
    revenue = _resolve_symbolic_amount(inputs["priorTaxYearRevenue"], rev_bound)
    return (workers < sb["workers"]["exclusiveUpperBound"]) and (revenue < rev_bound)


def evaluate_grant3(spec: dict, inputs: dict) -> bool:
    g3 = spec["additionalPermissions"]["grant3SmallCivilianGovernmentCapB"]
    for key in ("jurisdictionPopulation", "annualOperatingBudget", "controlledSovereignFundAum"):
        if g3[key]["operator"] != "<":
            raise ValueError(f"grant3 {key} must use strict '<' operator")
    budget_bound = float(g3["annualOperatingBudget"]["exclusiveUpperBoundUsd"])
    aum_bound = float(g3["controlledSovereignFundAum"]["exclusiveUpperBoundUsd"])
    pop = inputs["population"]
    budget = _resolve_symbolic_amount(inputs["annualOperatingBudget"], budget_bound)
    aum = _resolve_symbolic_amount(inputs["controlledSovereignFundAum"], aum_bound)
    return (
        pop < g3["jurisdictionPopulation"]["exclusiveUpperBound"]
        and budget < budget_bound
        and aum < aum_bound
    )


def _normalized_ws(text: str) -> str:
    return " ".join(text.replace("**", "").split())


def self_check(compact_root: Path, *, strict_lf: bool = False) -> dict:
    failures: list[str] = []
    digests: dict[str, str] = {}
    spec_path = compact_root / "compact-spec.json"
    if not spec_path.is_file():
        return {"mode": "self-check", "failures": [f"Missing {spec_path}"], "sha256": {}}

    spec = json.loads(spec_path.read_text(encoding="utf-8"))
    version = spec.get("version", "")
    if not _VERSION_RE.fullmatch(version):
        failures.append(f"Unexpected compact-spec.json version format: {version!r}")

    tag = "v" + version
    expected_url = f"{CANONICAL_REPO}/tree/{tag}"
    exp_spdx = expected_spdx(version)

    if spec.get("canonicalRepo") != CANONICAL_REPO:
        failures.append(f"canonicalRepo mismatch: {spec.get('canonicalRepo')!r}")
    if spec.get("pinnedCompact") != expected_url:
        failures.append(f"pinnedCompact mismatch: expected {expected_url!r}, got {spec.get('pinnedCompact')!r}")
    if spec.get("spdx") != exp_spdx:
        failures.append(f"spdx mismatch: expected {exp_spdx!r}, got {spec.get('spdx')!r}")
    if spec.get("sourceAvailable") is not True or spec.get("osiOpenSource") is not False:
        failures.append("sourceAvailable must be true and osiOpenSource must be false")
    if spec.get("smallBusinessGrant", {}).get("limitedByUniversalConditions") is not True:
        failures.append("smallBusinessGrant.limitedByUniversalConditions must be true")
    if spec.get("universalConditions", {}).get("appliesTo") != [
        "small_business_grant",
        "grant_1",
        "grant_2",
        "grant_3",
    ]:
        failures.append("universalConditions.appliesTo must cover all four grants")
    if spec.get("files") != list(LEGAL_FILES):
        failures.append(f"compact-spec.json files list must be {list(LEGAL_FILES)!r}")

    legal_texts: dict[str, str] = {}
    for name in LEGAL_FILES:
        path = compact_root / name
        if not path.is_file():
            failures.append(f"Missing canonical legal file: {name}")
            continue
        data, has_crlf = _lf_bytes(path)
        if strict_lf and has_crlf:
            failures.append(f"{name} contains CRLF line endings")
        digests[name] = _sha256(data)
        text = data.decode("utf-8")
        legal_texts[name] = text
        pins = [line for line in text.splitlines() if "Pinned-Compact:" in line]
        if pins != [f"Pinned-Compact: {expected_url}"]:
            failures.append(f"{name} must contain exactly one canonical Pinned-Compact line ({expected_url})")
        if tag not in text.splitlines()[0]:
            failures.append(f"{name} title line must include {tag}")
        for forbidden in ("REVIEW DRAFT ONLY", "<LICENSOR NAME>", "<PROJECT NAME>"):
            if forbidden in text:
                failures.append(f"{name} contains placeholder or draft marker: {forbidden}")

    # Verify numeric thresholds in prose match compact-spec.json
    if len(legal_texts) == 2:
        lic_ws = _normalized_ws(legal_texts["LICENSE"])
        perm_ws = _normalized_ws(legal_texts["LICENSE-ADDITIONAL-PERMISSIONS.md"])
        sb = spec["smallBusinessThresholds"]
        g3 = spec["additionalPermissions"]["grant3SmallCivilianGovernmentCapB"]
        prose_checks = [
            ("LICENSE", lic_ws, f"Fewer than {sb['workers']['exclusiveUpperBound']:,} people"),
            ("LICENSE", lic_ws, f"below USD {sb['annualRevenue']['exclusiveUpperBoundUsd']:,} in {sb['annualRevenue']['baseYear']} dollars"),
            ("LICENSE-ADDITIONAL-PERMISSIONS.md", perm_ws, f"fewer than {g3['jurisdictionPopulation']['exclusiveUpperBound']:,} total residents"),
            ("LICENSE-ADDITIONAL-PERMISSIONS.md", perm_ws, f"less than {g3['annualOperatingBudget']['exclusiveUpperBoundUsd']:,} USD ({g3['annualOperatingBudget']['baseYear']}), converted"),
            ("LICENSE-ADDITIONAL-PERMISSIONS.md", perm_ws, f"less than {g3['controlledSovereignFundAum']['exclusiveUpperBoundUsd']:,} USD ({g3['controlledSovereignFundAum']['baseYear']}, CPI-U adjusted)"),
            ("LICENSE-ADDITIONAL-PERMISSIONS.md", perm_ws.lower(), "article 4(3) of eu directive 2019/790"),
        ]
        for fname, hay, needle in prose_checks:
            if needle not in hay:
                failures.append(f"{fname} missing expected clause phrase: {needle!r}")

    # Evaluate all boundary fixtures
    fixtures = spec.get("boundaryVerificationFixtures", [])
    if len(fixtures) < 7:
        failures.append(f"Expected at least 7 boundaryVerificationFixtures, found {len(fixtures)}")
    for fx in fixtures:
        fid = fx["id"]
        try:
            if fid.startswith("small_business_"):
                actual = evaluate_small_business(spec, fx["inputs"])
            elif fid.startswith("grant3_"):
                actual = evaluate_grant3(spec, fx["inputs"])
            else:
                failures.append(f"Unknown fixture family: {fid}")
                continue
            if actual != fx["expectedQualified"]:
                failures.append(f"Boundary fixture {fid} failed: got {actual}, expected {fx['expectedQualified']}")
        except Exception as exc:
            failures.append(f"Boundary fixture {fid} raised {exc}")

    # Verify companion docs reference the active pinned tree URL
    for doc_name in ("README.md", "PINNING_GUIDE.md", "ROBOTS_AND_SIGNALS.txt"):
        doc_path = compact_root / doc_name
        if not doc_path.is_file():
            failures.append(f"Missing companion file: {doc_name}")
            continue
        doc_text = doc_path.read_text(encoding="utf-8")
        if expected_url not in doc_text:
            failures.append(f"{doc_name} does not reference {expected_url}")

    return {
        "mode": "self-check",
        "version": version,
        "spdx": exp_spdx,
        "pinnedCompact": expected_url,
        "sha256": digests,
        "fixturesChecked": len(fixtures),
        "failures": failures,
    }


def inspect_package(package_dir: Path, adopter_digests: dict[str, str]) -> tuple[dict[str, str], list[str]]:
    observed: dict[str, str] = {}
    failures: list[str] = []
    root = package_dir.resolve(strict=True)
    for name in PACKAGE_FILES:
        path = root / name
        if path.is_symlink() or path.resolve() != path or not path.is_file():
            failures.append(f"package missing or symlinked file: {name}")
            continue
        if path.stat().st_size > 1024 * 1024:
            failures.append(f"package file unexpectedly large (>1 MiB): {name}")
            continue
        data, _ = _lf_bytes(path)
        digest = _sha256(data)
        observed[name] = digest
        expected = adopter_digests.get(name)
        if expected and digest != expected:
            failures.append(f"package/{name} differs from adopter/{name}")
    return observed, failures


def check_adopter(
    compact_root: Path,
    adopter_root: Path,
    *,
    package_dir: Path | None = None,
    strict_lf: bool = False,
) -> dict:
    failures: list[str] = []
    compact_spec = json.loads((compact_root / "compact-spec.json").read_text(encoding="utf-8"))
    version = compact_spec["version"]
    tag = "v" + version
    pinned_url = compact_spec["pinnedCompact"]

    adopter_digests: dict[str, str] = {}
    compact_digests: dict[str, str] = {}

    for name in LEGAL_FILES:
        c_data, _ = _lf_bytes(compact_root / name)
        compact_digests[name] = _sha256(c_data)
        a_path = adopter_root / name
        if not a_path.is_file():
            failures.append(f"adopter missing {name}")
            continue
        a_data, has_crlf = _lf_bytes(a_path)
        if strict_lf and has_crlf:
            failures.append(f"adopter/{name} contains CRLF line endings")
        adopter_digests[name] = _sha256(a_data)
        if a_data != c_data:
            failures.append(f"adopter/{name} does not match canonical the-compact/{name} verbatim")

    notice_path = adopter_root / "NOTICE"
    if not notice_path.is_file():
        failures.append("adopter missing NOTICE")
    else:
        n_data, _ = _lf_bytes(notice_path)
        adopter_digests["NOTICE"] = _sha256(n_data)
        n_text = n_data.decode("utf-8")
        if "Required Notice:" not in n_text:
            failures.append("adopter/NOTICE missing 'Required Notice:' line")
        if tag not in n_text and pinned_url not in n_text:
            failures.append(f"adopter/NOTICE does not mention {tag} or {pinned_url}")

    comm_path = adopter_root / "COMMERCIAL_LICENSE.md"
    if not comm_path.is_file():
        failures.append("adopter missing COMMERCIAL_LICENSE.md")
    else:
        cm_data, _ = _lf_bytes(comm_path)
        adopter_digests["COMMERCIAL_LICENSE.md"] = _sha256(cm_data)

    package_digests = None
    if package_dir is not None:
        package_digests, pkg_failures = inspect_package(package_dir, adopter_digests)
        failures.extend(pkg_failures)

    return {
        "mode": "adopter",
        "version": version,
        "pinnedCompact": pinned_url,
        "adopter": str(adopter_root.resolve()),
        "compactSha256": compact_digests,
        "adopterSha256": adopter_digests,
        "packageSha256": package_digests,
        "failures": failures,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Verify The Compact repo, an adopting repo, or an extracted release package.")
    parser.add_argument("--compact", type=Path, default=DEFAULT_COMPACT_ROOT, help="Path to the-compact checkout")
    parser.add_argument("--self-check", action="store_true", help="Verify the-compact repository consistency (default if --adopter is omitted)")
    parser.add_argument("--adopter", type=Path, help="Verify an adopting repository against the-compact")
    parser.add_argument("--package", type=Path, help="Also verify loose license files in an extracted distribution archive (requires --adopter)")
    parser.add_argument("--strict-lf", action="store_true", help="Fail if legal files contain CRLF line endings on disk")
    args = parser.parse_args(argv)

    try:
        if args.adopter is not None:
            report = check_adopter(args.compact, args.adopter, package_dir=args.package, strict_lf=args.strict_lf)
        else:
            if args.package is not None:
                raise ValueError("--package requires --adopter")
            report = self_check(args.compact, strict_lf=args.strict_lf)
    except Exception as exc:
        print(f"Verification error: {exc}", file=sys.stderr)
        return 2

    print(json.dumps(report, indent=2))
    return 1 if report["failures"] else 0


if __name__ == "__main__":
    sys.exit(main())
