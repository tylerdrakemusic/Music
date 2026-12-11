import subprocess
from pathlib import Path


REPOSITORY_ROOT = Path(__file__).resolve().parents[1]


def test_cookie_exports_are_ignored_by_suffix() -> None:
    for filename in (".cookies.json", "session.cookies.json"):
        result = subprocess.run(
            [
                "git",
                "-C",
                str(REPOSITORY_ROOT),
                "check-ignore",
                "--no-index",
                "--",
                filename,
            ],
            check=False,
            capture_output=True,
            text=True,
            encoding="utf-8",
        )
        assert result.returncode == 0, f"{filename} is not ignored"