"""``PuPixelOffset`` is a displacement, not a mutable record.

It is held as a module-level constant and passed as a default argument -
``elmo.gl.text.world_text.DEFAULT_OFFSET_PX`` is both at once - and it sits
inside frozen dataclasses. These fix the properties that make that safe.
"""

import ast
import dataclasses
from pathlib import Path

import pytest

from picoui.native.offset import PuPixelOffset


def test_an_offset_carries_both_axes() -> None:
    """The two numbers callers actually want, by name."""
    offset = PuPixelOffset(x=6.0, y=-6.0)

    assert offset.x == 6.0
    assert offset.y == -6.0


def test_an_offset_cannot_be_changed_after_it_is_made() -> None:
    """The property a shared default depends on.

    Used as a default argument, a mutable offset is shared by every call
    that takes it, so one caller nudging ``x`` would move the offset for
    the whole process. The plain tuple this type replaced could not do
    that, and neither must this.
    """
    offset = PuPixelOffset(x=6.0, y=-6.0)

    with pytest.raises(dataclasses.FrozenInstanceError):
        offset.x = 999.0

    assert offset.x == 6.0


def test_offsets_compare_by_value() -> None:
    """Two offsets describing the same displacement are the same offset."""
    assert PuPixelOffset(x=6.0, y=-6.0) == PuPixelOffset(x=6.0, y=-6.0)
    assert PuPixelOffset(x=6.0, y=-6.0) != PuPixelOffset(x=-6.0, y=6.0)


def test_an_offset_is_hashable_so_its_holders_stay_hashable() -> None:
    """A mutable field costs its whole dataclass its hash.

    A frozen dataclass derives ``__hash__`` from its fields, so one
    unhashable field makes the whole value unhashable. That is what this
    guards: label types hold an offset and must stay usable as keys.
    """
    assert {PuPixelOffset(x=1.0, y=2.0): "nudge"}[PuPixelOffset(x=1.0, y=2.0)] == "nudge"

    @dataclasses.dataclass(frozen=True)
    class Holder:
        offset: PuPixelOffset

    assert hash(Holder(PuPixelOffset(x=1.0, y=2.0))) is not None


def test_the_package_defines_exactly_one_pixel_offset_and_it_is_frozen() -> None:
    """A second definition would be importable and would not be frozen.

    ``picoui/native/position.py`` held a byte-identical copy of this class,
    declared ``@dataclass`` rather than ``@dataclass(frozen=True)``, which
    nothing imported. An unfrozen copy is not a dead file: anything reaching
    for it gets a mutable value, and one used as a module-level constant and
    a default argument is shared process-wide - the hazard freezing this class
    was meant to remove.

    Read from source rather than by importing the package, so a module that
    needs Qt at import time cannot turn this into a false pass.
    """
    root = Path(__file__).resolve().parent.parent
    found: list[tuple[Path, bool]] = []
    for path in root.rglob("*.py"):
        tree = ast.parse(path.read_text(), filename=str(path))
        for node in ast.walk(tree):
            if not isinstance(node, ast.ClassDef) or node.name != "PuPixelOffset":
                continue
            frozen = any(
                isinstance(decorator, ast.Call)
                and any(
                    keyword.arg == "frozen"
                    and isinstance(keyword.value, ast.Constant)
                    and keyword.value.value is True
                    for keyword in decorator.keywords
                )
                for decorator in node.decorator_list
            )
            found.append((path.relative_to(root), frozen))

    assert len(found) == 1, f"expected one definition, found {found}"
    assert found[0][1], f"{found[0][0]} defines PuPixelOffset without frozen=True"
