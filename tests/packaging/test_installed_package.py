from importlib.metadata import distribution
from pathlib import Path

from packaging.requirements import Requirement
from packaging.utils import canonicalize_name

from papilio_locale import text


def test_wheel_keeps_language_and_calendar_dependencies_optional() -> None:
    package = distribution("papilio-locale")
    extras = package.metadata.get_all("Provides-Extra") or ()
    assert {"all", "dates", "calendars", "fa", "ja", "zh"} <= set(extras)
    requirements = [Requirement(spec) for spec in package.requires or ()]
    core = {canonicalize_name(dep.name) for dep in requirements if dep.marker is None}
    assert core == {"babel", "tzdata"}
    installed_file = text.__file__
    assert installed_file is not None
    assert Path(installed_file).with_name("py.typed").is_file()
    assert text.ascii_digits("۰۰١۲") == "0012"
