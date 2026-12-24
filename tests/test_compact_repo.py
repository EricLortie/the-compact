"""Unit tests for The Compact repository consistency and portable verifier."""
from __future__ import annotations

import json
from pathlib import Path
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import verify_compact  # noqa: E402


class CompactRepoTests(unittest.TestCase):
    def test_self_check_passes(self) -> None:
        report = verify_compact.self_check(ROOT)
        self.assertEqual(report["failures"], [], f"self-check failed: {report['failures']}")
        self.assertGreaterEqual(report["fixturesChecked"], 7)

    def test_strict_exclusive_boundary_bounds(self) -> None:
        spec = json.loads((ROOT / "compact-spec.json").read_text(encoding="utf-8"))
        self.assertFalse(verify_compact.evaluate_small_business(spec, {"workers": 100, "priorTaxYearRevenue": 0}))
        self.assertTrue(verify_compact.evaluate_small_business(spec, {"workers": 99, "priorTaxYearRevenue": 999999.99}))
        self.assertFalse(verify_compact.evaluate_small_business(spec, {"workers": 99, "priorTaxYearRevenue": 1000000}))

        self.assertFalse(
            verify_compact.evaluate_grant3(
                spec,
                {"population": 500000, "annualOperatingBudget": 0, "controlledSovereignFundAum": 0},
            )
        )
        self.assertTrue(
            verify_compact.evaluate_grant3(
                spec,
                {"population": 499999, "annualOperatingBudget": 499999999.99, "controlledSovereignFundAum": 499999999.99},
            )
        )
        self.assertFalse(
            verify_compact.evaluate_grant3(
                spec,
                {"population": 499999, "annualOperatingBudget": 500000000, "controlledSovereignFundAum": 0},
            )
        )
        self.assertFalse(
            verify_compact.evaluate_grant3(
                spec,
                {"population": 499999, "annualOperatingBudget": 0, "controlledSovereignFundAum": 500000000},
            )
        )

    def test_adopter_and_package_verification(self) -> None:
        spec = json.loads((ROOT / "compact-spec.json").read_text(encoding="utf-8"))
        tag = "v" + spec["version"]
        with tempfile.TemporaryDirectory() as tmp:
            adopter = Path(tmp) / "adopter"
            pkg = Path(tmp) / "package"
            adopter.mkdir()
            pkg.mkdir()

            for name in verify_compact.LEGAL_FILES:
                data = (ROOT / name).read_bytes().replace(b"\r\n", b"\n")
                (adopter / name).write_bytes(data)
                (pkg / name).write_bytes(data)

            notice = f"Example — NOTICE\n\nRequired Notice: Copyright (c) 2026 Example\nAdopts The Compact {tag}\n"
            comm = "# Commercial Licensing\n"
            (adopter / "NOTICE").write_text(notice, encoding="utf-8")
            (adopter / "COMMERCIAL_LICENSE.md").write_text(comm, encoding="utf-8")
            (pkg / "NOTICE").write_text(notice, encoding="utf-8")
            (pkg / "COMMERCIAL_LICENSE.md").write_text(comm, encoding="utf-8")

            # Clean adopter + package passes
            ok = verify_compact.check_adopter(ROOT, adopter, package_dir=pkg)
            self.assertEqual(ok["failures"], [])

            # 1-byte tamper in adopter LICENSE fails
            (adopter / "LICENSE").write_bytes((adopter / "LICENSE").read_bytes() + b" ")
            tampered = verify_compact.check_adopter(ROOT, adopter, package_dir=pkg)
            self.assertTrue(any("adopter/LICENSE" in f for f in tampered["failures"]))

            # Missing NOTICE in package fails
            (adopter / "LICENSE").write_bytes((ROOT / "LICENSE").read_bytes().replace(b"\r\n", b"\n"))
            (pkg / "NOTICE").unlink()
            missing_pkg = verify_compact.check_adopter(ROOT, adopter, package_dir=pkg)
            self.assertTrue(any("package missing" in f and "NOTICE" in f for f in missing_pkg["failures"]))

    def test_expected_spdx_helper(self) -> None:
        self.assertEqual(verify_compact.expected_spdx("0.11-pre1.0"), "LicenseRef-Commons-Compact-0.11-pre1")
        self.assertEqual(verify_compact.expected_spdx("1.0.0-rc1"), "LicenseRef-Commons-Compact-1.0.0-rc1")
        self.assertEqual(verify_compact.expected_spdx("1.0.0"), "LicenseRef-Commons-Compact-1.0.0")


if __name__ == "__main__":
    unittest.main()
