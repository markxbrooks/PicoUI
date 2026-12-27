"""Tests for the screen-position value type."""

import dataclasses

import pytest

from picoui.native.offset import PuPixelOffset
from picoui.native.position import PuScreenPosition


def test_it_carries_both_axes() -> None:
    """A point is its two pixel distances from the top-left corner."""
    point = PuScreenPosition(x=12.0, y=16.0)

    assert point.x == pytest.approx(12.0)
    assert point.y == pytest.approx(16.0)


def test_it_cannot_be_moved_by_whoever_receives_it() -> None:
    """A projection result is a reading, not a mutable scratch value."""
    point = PuScreenPosition(x=1.0, y=2.0)

    with pytest.raises(dataclasses.FrozenInstanceError):
        point.x = 99.0  # type: ignore[misc]


def test_it_compares_by_value() -> None:
    """Two points at the same pixel are the same point."""
    assert PuScreenPosition(3.0, 4.0) == PuScreenPosition(3.0, 4.0)
    assert PuScreenPosition(3.0, 4.0) != PuScreenPosition(4.0, 3.0)


def test_it_is_hashable_so_its_holders_stay_hashable() -> None:
    """Freezing a class is wasted if one field costs it its hash."""

    @dataclasses.dataclass(frozen=True)
    class Holder:
        where: PuScreenPosition

    assert hash(Holder(PuScreenPosition(1.0, 2.0))) is not None


def test_displacing_a_point_returns_a_new_one() -> None:
    """The original has to survive: callers hold points as frame state."""
    origin = PuScreenPosition(100.0, 200.0)

    moved = origin.offset_by(PuPixelOffset(6.0, -6.0))

    assert moved == PuScreenPosition(106.0, 194.0)
    assert origin == PuScreenPosition(100.0, 200.0)


def test_a_point_and_a_displacement_are_not_interchangeable() -> None:
    """Both hold two floats, so only the type tells them apart.

    Swapping them is the mistake this class exists to catch, and it is silent:
    the arithmetic succeeds either way and the error surfaces as a label in
    the wrong place, many frames later.
    """
    assert PuScreenPosition(6.0, -6.0) != PuPixelOffset(6.0, -6.0)


def test_it_converts_to_a_tuple_for_qt_and_numpy() -> None:
    """Tuples survive only at the boundary with code that demands them."""
    assert PuScreenPosition(3.5, 4.5).to_tuple() == (3.5, 4.5)
