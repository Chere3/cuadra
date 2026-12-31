"""La raíz de datos debe pertenecer a cuadra, no al entorno de Python."""
import pytest


def test_project_root_from_checkout(monkeypatch, tmp_path):
    from finance import config

    (tmp_path / "config").mkdir()
    source = tmp_path / "src" / "finance"
    source.mkdir(parents=True)
    monkeypatch.delenv("FINANCE_ROOT", raising=False)
    monkeypatch.setattr(config, "__file__", str(source / "config.py"))
    assert config.project_root() == str(tmp_path)


def test_project_root_explicit_override(monkeypatch, tmp_path):
    from finance import config

    monkeypatch.setenv("FINANCE_ROOT", str(tmp_path))
    assert config.project_root() == str(tmp_path)


def test_project_root_from_installed_package_requires_env(monkeypatch, tmp_path):
    from finance import config

    # Incluso un venv ubicado dentro de un checkout debe usar una raíz explícita.
    (tmp_path / "config").mkdir()
    (tmp_path / "src").mkdir()
    installed = tmp_path / "venv" / "lib" / "python" / "site-packages" / "finance" / "config.py"
    monkeypatch.delenv("FINANCE_ROOT", raising=False)
    monkeypatch.setattr(config, "__file__", str(installed))
    with pytest.raises(RuntimeError, match="FINANCE_ROOT"):
        config.project_root()


def test_cuadra_entrypoint_help_uses_installed_command_name(monkeypatch):
    import sys
    from finance import cli

    monkeypatch.setattr(sys, "argv", ["cuadra"])
    assert cli.build_parser().prog == "cuadra"
    monkeypatch.setattr(sys, "argv", ["cli.py"])
    assert cli.build_parser().prog == "finance"
