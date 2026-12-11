from pathlib import Path

from packaging.requirements import Requirement
from packaging.version import Version


REQUIREMENTS_PATH = Path(__file__).resolve().parents[1] / "requirements.txt"


def _requirement_for(package_name: str) -> Requirement:
    for line in REQUIREMENTS_PATH.read_text(encoding="utf-8").splitlines():
        requirement_text = line.split("#", 1)[0].strip()
        if not requirement_text:
            continue
        requirement = Requirement(requirement_text)
        if requirement.name.lower() == package_name.lower():
            return requirement
    raise AssertionError(f"Missing requirement for {package_name}")


def test_image_and_pdf_dependencies_exclude_audited_affected_versions() -> None:
    pillow = _requirement_for("Pillow").specifier
    pypdf = _requirement_for("pypdf").specifier

    assert not pillow.contains("12.9.9")
    assert pillow.contains("13.0.0")
    assert not pypdf.contains("6.21.3")
    assert pypdf.contains("6.21.4")


def test_music_venv_dependencies_exclude_audited_affected_versions() -> None:
    vulnerable_to_fixed = {
        "certifi": ("2026.7.22", "2026.10.18"),
        "filelock": ("3.29.0", "4.3.0"),
        "fsspec": ("2026.4.0", "2026.6.0"),
        "pip": ("26.1.1", "26.1.2"),
        "setuptools": ("65.5.0", "84.1.0"),
        "torch": ("2.12.0", "2.13.0"),
        "urllib3": ("2.7.0", "2.8.0"),
        "werkzeug": ("3.1.8", "3.1.9"),
    }

    for package, (vulnerable, fixed) in vulnerable_to_fixed.items():
        specifier = _requirement_for(package).specifier
        assert not specifier.contains(Version(vulnerable)), (
            f"{package} requirement still allows vulnerable {vulnerable}"
        )
        assert specifier.contains(Version(fixed)), (
            f"{package} requirement excludes fixed {fixed}"
        )


def test_python_dotenv_is_declared_for_music_environment() -> None:
    requirement = _requirement_for("python-dotenv")

    assert requirement.specifier.contains(Version("1.2.2"))