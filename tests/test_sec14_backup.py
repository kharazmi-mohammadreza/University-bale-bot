"""SEC-14: Backup script + file-permission hardening.

Hermetic tests: create temporary source files and patch the backup module's
globals so tests do not depend on real repo files (which are .gitignored and
absent on CI).
"""
import importlib
import stat
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import scripts.backup as backup_mod


def _run_backup_with_temp_sources(tmp_root: Path) -> list[str]:
    """Set up temp sources, monkeypatch module globals, run backup(), restore."""
    # Create temp source files that the backup script knows about.
    src_dir = tmp_root / "src"
    src_dir.mkdir(parents=True, exist_ok=True)
    (src_dir / ".env").write_text("BOT_TOKEN=dummy\n", encoding="utf-8")
    (src_dir / "data").mkdir(exist_ok=True)
    (src_dir / "data" / "helpdesk.db").write_bytes(b"SQLite format 3\x00")
    (src_dir / "app.log").write_text("log line\n", encoding="utf-8")

    # Destination and source mapping for this run.
    backup_dir = tmp_root / "backups"
    sources = [
        (".env", src_dir / ".env"),
        ("data/helpdesk.db", src_dir / "data" / "helpdesk.db"),
        ("app.log", src_dir / "app.log"),
    ]

    # Save originals and patch.
    orig_dir = backup_mod.BACKUP_DIR
    orig_sources = backup_mod.BACKUP_SOURCES
    try:
        backup_mod.BACKUP_DIR = backup_dir
        backup_mod.BACKUP_SOURCES = sources
        return backup_mod.backup()
    finally:
        backup_mod.BACKUP_DIR = orig_dir
        backup_mod.BACKUP_SOURCES = orig_sources


def test_backup_creates_directory() -> None:
    """Backup directory should exist after running backup."""
    with tempfile.TemporaryDirectory() as td:
        _run_backup_with_temp_sources(Path(td))
        backup_dir = Path(td) / "backups"
        assert backup_dir.exists(), "Backup directory not created"


def test_backup_creates_files() -> None:
    """Backup should produce at least one backup file (actually all three)."""
    with tempfile.TemporaryDirectory() as td:
        created = _run_backup_with_temp_sources(Path(td))
        assert len(created) == 3, f"Expected 3 backup files, got {len(created)}: {created}"


def test_backup_files_exist() -> None:
    """All declared backup sources that exist should have a backup copy."""
    with tempfile.TemporaryDirectory() as td:
        created = _run_backup_with_temp_sources(Path(td))
        assert created, "backup produced nothing"
        for path_str in created:
            p = Path(path_str)
            assert p.exists(), f"Backup file missing: {path_str}"
            # File should be readable by owner (owner rw = 0o600 -> S_IRUSR set)
            mode = p.stat().st_mode
            assert mode & stat.S_IRUSR, f"{path_str} not owner-readable"


if __name__ == "__main__":
    test_backup_creates_directory()
    test_backup_creates_files()
    test_backup_files_exist()
    print("SEC-14 tests passed.")