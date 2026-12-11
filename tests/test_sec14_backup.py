"""SEC-14: Backup script + file-permission hardening."""
import os
import stat
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from scripts.backup import backup, BACKUP_DIR


def test_backup_creates_directory() -> None:
    """Backup directory should exist after running backup."""
    created = backup()
    assert BACKUP_DIR.exists(), "Backup directory not created"


def test_backup_creates_files() -> None:
    """Backup should produce at least one backup file."""
    created = backup()
    assert len(created) > 0, "No files were backed up"


def test_backup_files_exist() -> None:
    """All declared backup sources that exist should have a backup copy."""
    created = backup()
    for path_str in created:
        p = Path(path_str)
        assert p.exists(), f"Backup file missing: {path_str}"
        # File should be readable by owner
        mode = p.stat().st_mode
        assert mode & stat.S_IRUSR, f"{path_str} not owner-readable"


if __name__ == "__main__":
    test_backup_creates_directory()
    test_backup_creates_files()
    test_backup_files_exist()
    print("SEC-14 tests passed.")