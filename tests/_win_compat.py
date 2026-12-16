from pathlib import Path
import unittest


def symlink_or_skip(link: Path, target: Path, *, target_is_directory: bool = False) -> None:
    try:
        link.symlink_to(target, target_is_directory=target_is_directory)
    except OSError as exc:
        if getattr(exc, 'winerror', None) == 1314 or 'privilege' in str(exc).lower():
            raise unittest.SkipTest(
                'Symlinks require elevated privileges or Developer Mode on Windows (WinError 1314)'
            ) from exc
        raise
