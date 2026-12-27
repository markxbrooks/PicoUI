"""Pixel offset."""

from dataclasses import dataclass


@dataclass(frozen=True)
class PuPixelOffset:
    """A displacement in pixels, not a position.

    Frozen for the same reason as :class:`~picoui.native.margin.PuMargins`:
    callers hold these as module-level constants and pass them as default
    arguments, and a mutable default is shared by every call that takes it,
    so one caller nudging ``x`` would move the offset for the whole process.

    Being frozen also makes it hashable, which lets it sit in a frozen
    dataclass without costing that class its own hash.

    :param x: Horizontal offset in pixels
    :param y: Vertical offset in pixels
    """

    x: float
    y: float
