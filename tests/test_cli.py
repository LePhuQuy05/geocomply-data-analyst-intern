from pathlib import Path

import pytest

from geofraud.__main__ import main


def test_cli_prints_full_report(
    capsys: pytest.CaptureFixture[str],
) -> None:
    exit_code = main([])
    captured = capsys.readouterr()

    assert exit_code == 0
    assert "GEOTECH ACCOUNT-TAKEOVER CASE" in captured.out
    assert "PART 2 - RULE METRICS" in captured.out


def test_cli_sql_mode_prints_only_shared_devices(
    capsys: pytest.CaptureFixture[str],
) -> None:
    exit_code = main(["--sql"])
    captured = capsys.readouterr()

    assert exit_code == 0
    assert "A8:20:66:58:8D:41" in captured.out
    assert "GEOTECH ACCOUNT-TAKEOVER CASE" not in captured.out


def test_cli_writes_output_directory(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    exit_code = main(["--output-dir", str(tmp_path)])
    captured = capsys.readouterr()

    assert exit_code == 0
    assert "Wrote:" in captured.out
    assert (tmp_path / "part1_transaction_evidence.csv").exists()
