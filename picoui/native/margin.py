"""
Margins
"""
from dataclasses import dataclass


@dataclass(frozen=True)
class PuMargins:
    """Horizontal and vertical margin, in pixels.

    Frozen because callers hold these as module-level constants and pass
    them as default arguments. A mutable default is shared by every call
    that takes it, so one caller nudging ``x`` would move the margin for
    the whole process - the plain tuple this replaced could not do that.

    :param x: Horizontal margin in pixels
    :param y: Vertical margin in pixels
    """

    x: float
    y: float
