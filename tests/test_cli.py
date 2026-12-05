"""CLI smoke tests."""

from pathlib import Path

from typer.testing import CliRunner

from scicomm_studio.cli import app

runner = CliRunner()


def test_version():
    result = runner.invoke(app, ["version"])
    assert result.exit_code == 0
    assert "scicomm-studio" in result.stdout


def test_new_mock(tmp_path: Path):
    result = runner.invoke(
        app,
        [
            "new",
            "量子纠缠",
            "--mock",
            "--out",
            str(tmp_path),
            "--format",
            "md,xlsx,json",
        ],
    )
    assert result.exit_code == 0, result.stdout
    dest = tmp_path / "量子纠缠"
    assert (dest / "package.md").is_file()
    assert (dest / "package.xlsx").is_file()
    assert (dest / "package.json").is_file()
    md = (dest / "package.md").read_text(encoding="utf-8")
    assert "量子纠缠" in md


def test_new_rejects_bad_parts(tmp_path: Path):
    result = runner.invoke(
        app,
        ["new", "x", "--mock", "--parts", "nope", "--out", str(tmp_path)],
    )
    assert result.exit_code == 2
