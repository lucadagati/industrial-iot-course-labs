"""CAN example 3: PyQt dashboard for speed frames."""

import can
from PyQt5.QtWidgets import QApplication, QWidget, QGridLayout, QProgressBar, QLabel
from PyQt5.QtCore import Qt, QTimer


class Tachometer(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.tachometer = QProgressBar(self)
        self.tachometer.setOrientation(Qt.Vertical)
        self.tachometer.setRange(0, 170)
        self.tachometer.setValue(0)

        self.speed_label = QLabel("Speed: 0 km/h", self)
        self.speed_label.setAlignment(Qt.AlignCenter)

        grid = QGridLayout()
        grid.addWidget(self.tachometer, 0, 0)
        grid.addWidget(self.speed_label, 1, 0)
        self.setLayout(grid)

        self.bus = can.interface.Bus(channel="vcan0", bustype="socketcan")

        self.timer = QTimer()
        self.timer.timeout.connect(self.readCAN)
        self.timer.start(10)

    def readCAN(self):
        message = self.bus.recv()
        if message.arbitration_id == 0x123:
            speed = message.data[0]
            self.tachometer.setValue(speed)
            self.speed_label.setText(f"Speed: {speed} km/h")

    def closeEvent(self, event):
        self.timer.stop()
        self.bus.shutdown()


class TachometerWidget(QWidget):
    def __init__(self):
        super().__init__()
        self.tachometer = Tachometer()
        self.initUI()

    def initUI(self):
        grid = QGridLayout()
        grid.addWidget(self.tachometer, 0, 0)
        self.setLayout(grid)
        self.setWindowTitle("Tachometer Widget")
        self.setGeometry(100, 100, 200, 400)
        self.show()


if __name__ == "__main__":
    app = QApplication([])
    window = TachometerWidget()
    app.exec_()
