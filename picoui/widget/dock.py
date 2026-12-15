from PySide6.QtCore import Qt
from dataclasses import dataclass

from PySide6.QtWidgets import QDockWidget, QWidget


@dataclass
class DockWidgetSpec:
    """DockWidgetSpec"""
    name: str = ""
    label: str = ""
    widget: QWidget = None
    minimum_width: int = 0
    maximum_width: int = 0


def create_tools_dock_widget_from_spec(parent, spec: DockWidgetSpec) -> QDockWidget:
    """create tools dock widget from spec"""
    dock_widget = QDockWidget(spec.label, parent)
    # Named so the window layout (dock side, floating, hidden) is saved.
    dock_widget.setObjectName(spec.name)
    dock_widget.setWidget(spec.widget)
    dock_widget.setAllowedAreas(
        Qt.LeftDockWidgetArea | Qt.RightDockWidgetArea
    )
    dock_widget.setFeatures(
        QDockWidget.DockWidgetMovable
        | QDockWidget.DockWidgetFloatable
        | QDockWidget.DockWidgetClosable
    )
    dock_widget.setMinimumWidth(spec.minimum_width)
    dock_widget.setMaximumWidth(spec.maximum_width)
    return dock_widget