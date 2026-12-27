"""``PuMargins`` is a value, not a mutable record.

Callers hold margins as module-level constants and pass them as default
arguments, where one is shared by every call that takes it. These fix the
properties that make that safe.
"""

import dataclasses

import pytest

from picoui.native.margin import PuMargins


def test_a_margin_carries_both_axes() -> None:
    """The two numbers callers actually want, by name."""
    margins = PuMargins(x=12.0, y=16.0)

    assert margins.x == 12.0
    assert margins.y == 16.0


def test_a_margin_cannot_be_changed_after_it_is_made() -> None:
    """The property a shared default depends on.

    Used as a default argument, a mutable margin is shared by every call
    that takes it, so one caller nudging ``x`` would move the margin for
    the whole process. The plain tuple this type replaced could not do
    that, and neither must this.
    """
    margins = PuMargins(x=12.0, y=16.0)

    with pytest.raises(dataclasses.FrozenInstanceError):
        margins.x = 999.0

    assert margins.x == 12.0


def test_margins_compare_by_value() -> None:
    """Two margins describing the same inset are the same margin."""
    assert PuMargins(x=12.0, y=16.0) == PuMargins(x=12.0, y=16.0)
    assert PuMargins(x=12.0, y=16.0) != PuMargins(x=16.0, y=12.0)


def test_a_margin_can_be_a_dict_key() -> None:
    """Being frozen makes it hashable, so it can key a layout cache."""
    assert {PuMargins(x=1.0, y=2.0): "inset"}[PuMargins(x=1.0, y=2.0)] == "inset"
