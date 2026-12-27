"""Screen position."""

from dataclasses import dataclass

from picoui.native.offset import PuPixelOffset


@dataclass(frozen=True)
class PuScreenPosition:
    """A point in widget pixels, top-left origin.

    A position, not a displacement: the distinction
    :class:`~picoui.native.offset.PuPixelOffset` exists for. Both carry two
    floats, so nothing but the type stops a caller adding two positions
    together or projecting to an offset, and both mistakes land silently a
    long way from where the value was made.

    Frozen for the same reasons as :class:`PuPixelOffset`: a position returned
    from a projection should not be edited in place by whoever receives it,
    and being hashable lets it sit inside another frozen value.

    :param x: Distance from the left edge in pixels
    :param y: Distance from the top edge in pixels
    """

    x: float
    y: float

    def offset_by(self, offset: PuPixelOffset) -> "PuScreenPosition":
        """Return this point displaced by ``offset``.

        Position plus displacement is the only addition of the two that makes
        sense, so it is the only one spelled out here.

        :param offset: Displacement to apply, in pixels
        :return: A new point; this one is unchanged
        """
        return PuScreenPosition(x=self.x + offset.x, y=self.y + offset.y)

    def to_tuple(self) -> tuple[float, float]:
        """Return ``(x, y)`` for Qt and numpy calls that want a plain pair.

        :return: The point as a tuple
        """
        return self.x, self.y
