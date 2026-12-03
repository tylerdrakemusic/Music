from pathlib import Path

from packaging.requirements import Requirement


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

    assert not pillow.contains("12.3.0")
    assert pillow.contains("13.0.0")
    assert not pypdf.contains("6.21.3")
    assert pypdf.contains("6.21.4")