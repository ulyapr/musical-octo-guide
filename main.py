from PyQt6.QtWidgets import (
    QApplication,
    QDialog
)
from PyQt6 import uic
from PyQt6.QtGui import QColor, QPainter
import random
import sys

class Round1(QDialog):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        uic.loadUi('UI.ui', self)

        self.do_paint = False
        self.rounds = []

        self.pushButton.clicked.connect(self.trigger_round)

    def trigger_round(self):
        self.do_paint = True

        self.update()

    def paintEvent(self, event):
        if self.do_paint:
            d = random.randint(20, 150)
            x = random.randint(0, self.width() - d)
            y = random.randint(0, self.height() - d)
            self.rounds.append([d, x, y])

            qp = QPainter()
            qp.begin(self)
            self.draw_round(qp)
            qp.end()
            self.do_paint = False

    def draw_round(self, qp):
        qp.setBrush(QColor(255, 255, 0))

        for d, x, y in self.rounds:
            qp.drawEllipse(x, y, d, d)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    res = Round1()
    res.show()
    sys.exit(app.exec())

