from pathlib import Path
from PyQt6 import uic
from PyQt6.QtWidgets import QApplication

from controller import CateringController


def main() -> None:
    """Open the scheduler."""
    app = QApplication([])
    ui_path = Path(__file__).with_name("catering.ui")
    window = uic.loadUi(str(ui_path))
    controller = CateringController(window)
    window.show()
    app.exec()


if __name__ == "__main__":
    main()