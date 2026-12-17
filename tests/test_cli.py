"""Tests for the CLI end-to-end commands."""

import os

from ce_logger.cli import main


def test_add_and_list_and_export(tmp_path):
    storage = str(tmp_path / "entries.json")
    assert (
        main(
            [
                "add",
                "--course",
                "Opioid Safety",
                "--provider",
                "Indiana CE",
                "--hours",
                "2",
                "--date",
                "2026-02-10",
                "--category",
                "opioid",
                "--storage",
                storage,
            ]
        )
        == 0
    )
    assert (
        main(
            [
                "add",
                "--course",
                "Pain Management",
                "--provider",
                "CE Plus",
                "--hours",
                "3",
                "--date",
                "2026-03-01",
                "--category",
                "pain",
                "--storage",
                storage,
            ]
        )
        == 0
    )

    out = str(tmp_path / "hours.csv")
    assert main(["export", "--out", out, "--storage", storage]) == 0
    assert os.path.exists(out)

    assert (
        main(
            [
                "renewal",
                "--renewal-date",
                "2026-12-31",
                "--required-hours",
                "30",
                "--storage",
                storage,
            ]
        )
        == 0
    )


def test_add_rejects_invalid(tmp_path):
    storage = str(tmp_path / "entries.json")
    assert (
        main(
            [
                "add",
                "--course",
                "",
                "--provider",
                "Indiana CE",
                "--hours",
                "-1",
                "--date",
                "2026-02-30",
                "--category",
                "",
                "--storage",
                storage,
            ]
        )
        == 1
    )
