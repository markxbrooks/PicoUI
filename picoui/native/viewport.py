"""Viewport size."""

from dataclasses import dataclass


@dataclass(frozen=True)
class ViewportSize:
    """The drawable area in widget pixels, width and height as one value.

    Width and height are one measurement, and splitting them across two
    parameters lets a caller pass them in the wrong order or pass only one of
    a resized pair. Both mistakes are silent: the first mirrors the image, the
    second stretches it.

    **Widget pixels, not framebuffer pixels.** A viewport scaled by the device
    pixel ratio is a different quantity and must not be carried in this type
    without converting back first.

    Frozen for the same reasons as :class:`~picoui.native.offset.PixelOffset`:
    a size read from a widget should not be edited in place by whoever
    receives it, and being hashable lets it sit inside another frozen value.

    A zero size is representable on purpose. A widget reports ``0`` before its
    first layout and while collapsed, so rejecting it here would raise during
    ordinary startup; callers that cannot divide by zero ask
    :attr:`has_area` instead.

    :param width: Drawable width in widget pixels
    :param height: Drawable height in widget pixels
    """

    width: int
    height: int

    @property
    def has_area(self) -> bool:
        """Whether this size can be drawn into.

        A zero in either axis divides by zero in every pixel-to-NDC
        conversion, so this is the guard those conversions need rather than a
        validation error at construction.

        :return: ``True`` when both axes are positive
        """
        return self.width > 0 and self.height > 0

    def to_tuple(self) -> tuple[int, int]:
        """Return ``(width, height)`` for Qt and numpy calls wanting a pair.

        :return: The size as a tuple
        """
        return self.width, self.height
