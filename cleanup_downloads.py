#!/usr/bin/env python3
"""Delete files and directories older than N days from a target folder.

Default target: /user/download/
Default age: 90 days
"""

from __future__ import annotations

import argparse
import shutil
import time
from pathlib import Path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Delete files/directories older than a threshold in days."
    )
    parser.add_argument(
        "--path",
        default="/user/download/",
        help="Target directory to clean (default: /user/download/)",
    )
    parser.add_argument(
        "--days",
        type=int,
        default=90,
        help="Delete items older than this many days (default: 90)",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Show what would be deleted without removing anything",
    )
    return parser.parse_args()


def is_older_than(path: Path, cutoff_timestamp: float) -> bool:
    """Return True if file/dir modification time is older than cutoff."""
    return path.stat().st_mtime < cutoff_timestamp


def cleanup_folder(folder: Path, days: int, dry_run: bool = False) -> tuple[int, int]:
    """Delete old files/directories under folder.

    Returns:
        (files_deleted, directories_deleted)
    """
    cutoff = time.time() - (days * 24 * 60 * 60)
    files_deleted = 0
    dirs_deleted = 0

    for item in folder.iterdir():
        try:
            if not is_older_than(item, cutoff):
                continue

            if item.is_file() or item.is_symlink():
                if dry_run:
                    print(f"[DRY-RUN] Would delete file: {item}")
                else:
                    item.unlink()
                    print(f"Deleted file: {item}")
                files_deleted += 1
            elif item.is_dir():
                if dry_run:
                    print(f"[DRY-RUN] Would delete directory: {item}")
                else:
                    shutil.rmtree(item)
                    print(f"Deleted directory: {item}")
                dirs_deleted += 1
        except FileNotFoundError:
            print(f"Skipped (not found): {item}")
        except PermissionError:
            print(f"Skipped (permission denied): {item}")

    return files_deleted, dirs_deleted


def main() -> None:
    args = parse_args()
    target = Path(args.path).expanduser().resolve()

    if not target.exists() or not target.is_dir():
        raise SystemExit(f"Target path is not a valid directory: {target}")

    files_deleted, dirs_deleted = cleanup_folder(target, days=args.days, dry_run=args.dry_run)

    mode = "Dry-run complete" if args.dry_run else "Cleanup complete"
    print(f"{mode}. Files: {files_deleted}, Directories: {dirs_deleted}")


if __name__ == "__main__":
    main()
