"""Tests for :class:`~picoui.native.viewport.ViewportSize`."""

import pytest

from picoui.native.viewport import ViewportSize


def test_the_two_axes_are_carried_as_one_value() -> None:
    size = ViewportSize(width=1041, height=318)

    assert (size.width, size.height) == (1041, 318)
    assert size.to_tuple() == (1041, 318)


def test_a_size_cannot_be_edited_in_place() -> None:
    size = ViewportSize(width=800, height=600)

    with pytest.raises(AttributeError):
        size.width = 1024


def test_equal_sizes_are_interchangeable_and_hashable() -> None:
    """Hashable so it can sit inside another frozen value."""
    first = ViewportSize(width=800, height=600)
    second = ViewportSize(width=800, height=600)

    assert first == second
    assert hash(first) == hash(second)
    assert len({first, second}) == 1


def test_a_square_size_is_not_confused_with_its_transpose() -> None:
    assert ViewportSize(width=800, height=600) != ViewportSize(
        width=600, height=800
    )


@pytest.mark.parametrize(
    "width,height",
    [(0, 0), (0, 600), (800, 0), (-1, 600), (800, -1)],
)
def test_a_size_with_no_area_is_representable_but_reports_it(
    width: int,
    height: int,
) -> None:
    """A widget reports zero before its first layout, so this must not raise."""
    assert ViewportSize(width=width, height=height).has_area is False


def test_a_positive_size_has_area() -> None:
    assert ViewportSize(width=1, height=1).has_area is True
