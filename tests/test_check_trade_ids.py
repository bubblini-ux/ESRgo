"""Tests for scripts/check_trade_ids.py (standard library unittest only)."""

from __future__ import annotations

import contextlib
import importlib.util
import io
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent.parent / "scripts" / "check_trade_ids.py"
_spec = importlib.util.spec_from_file_location("check_trade_ids", SCRIPT)
check = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(check)


def run(trades_dir: Path, expected_count: int) -> tuple[int, str]:
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = check.main(
            ["--trades-dir", str(trades_dir), "--expected-count", str(expected_count)]
        )
    return code, out.getvalue()


class CheckTradeIdsTest(unittest.TestCase):
    def make_catalog(self, files: dict[str, str]) -> Path:
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        for name, body in files.items():
            (root / name).write_text(body, encoding="utf-8")
        return root

    def test_real_catalog_passes(self):
        code, out = run(check.DEFAULT_TRADES_DIR, 108)
        self.assertEqual(code, 0, out)
        self.assertIn("108 entries", out)

    def test_valid_catalog_across_files(self):
        root = self.make_catalog(
            {"a.md": "# A\n\n1. One\n2. Two\n", "b.md": "# B\n\n3. Three\n"}
        )
        self.assertEqual(run(root, 3)[0], 0)

    def test_reports_gaps(self):
        root = self.make_catalog({"a.md": "1. One\n4. Four\n"})
        code, out = run(root, 4)
        self.assertEqual(code, 1)
        self.assertIn("missing IDs 2, 3", out)

    def test_reports_duplicates_with_locations(self):
        root = self.make_catalog({"a.md": "1. One\n2. Two\n", "b.md": "\n2. Again\n"})
        code, out = run(root, 2)
        self.assertEqual(code, 1)
        self.assertIn("Duplicate ID 2 (2x): a.md:2, b.md:2", out)

    def test_reports_out_of_range(self):
        root = self.make_catalog({"a.md": "1. One\n2. Two\n3. Extra\n"})
        code, out = run(root, 2)
        self.assertEqual(code, 1)
        self.assertIn("Out-of-range ID 3", out)

    def test_missing_directory(self):
        with contextlib.redirect_stderr(io.StringIO()):
            code = check.main(["--trades-dir", "/nonexistent/trades-dir"])
        self.assertEqual(code, 2)


if __name__ == "__main__":
    unittest.main()
