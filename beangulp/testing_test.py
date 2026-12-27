"""Regression tests for importer expectation files."""

import datetime

from beangulp import testing


def _legacy_default_open(filepath, mode, *, encoding=None):
    """Model a non-UTF-8 platform default without changing the process locale."""
    return open(filepath, mode, encoding=encoding or "gbk")


def test_write_expected_file_uses_utf8(tmp_path, monkeypatch):
    monkeypatch.setattr(testing, "open", _legacy_default_open, raising=False)
    expected = tmp_path / "statement.csv.beancount"
    testing.write_expected_file(
        str(expected), "Assets:Bank", datetime.date(2025, 1, 1), "账单.csv", []
    )
    assert ";; Name: 账单.csv" in expected.read_bytes().decode("utf-8")


def test_compare_expected_reads_utf8(tmp_path, monkeypatch):
    monkeypatch.setattr(testing, "open", _legacy_default_open, raising=False)
    expected = tmp_path / "statement.csv.beancount"
    expected.write_text(
        ";; Account: Assets:Bank\n;; Date: 2025-01-01\n;; Name: 账单.csv\n",
        encoding="utf-8",
    )
    assert (
        testing.compare_expected(
            str(expected), "Assets:Bank", datetime.date(2025, 1, 1), "账单.csv", []
        )
        == []
    )
