from pathlib import Path
from unittest.mock import patch

from typer.testing import CliRunner

from json_server_py.cli import app

runner = CliRunner()


def test_cli_requires_valid_json_file() -> None:
    result = runner.invoke(app, ["--db", "missing.json"])

    assert result.exit_code == 1
    assert "JSON 文件不存在" in result.stderr


def test_cli_rejects_invalid_port(tmp_path: Path) -> None:
    db_file = tmp_path / "db.json"
    db_file.write_text("{}", encoding="utf-8")

    result = runner.invoke(app, ["--db", str(db_file), "--port", "70000"])

    assert result.exit_code == 1
    assert "端口必须在 1-65535 范围内" in result.stderr


def test_cli_starts_with_valid_database(tmp_path: Path) -> None:
    db_file = tmp_path / "db.json"
    db_file.write_text('{"posts": []}', encoding="utf-8")

    with patch("json_server_py.cli.run_server") as run_server:
        result = runner.invoke(app, ["--db", str(db_file), "--port", "8001"])

    assert result.exit_code == 0
    assert "json-server-py is running" in result.stdout
    assert "Resources: posts" in result.stdout
    run_server.assert_called_once()
