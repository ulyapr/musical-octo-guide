from PyQt6 import QtWidgets
from PyQt6.QtWidgets import (
    QApplication,
    QDialog,
    QPushButton
)
from PyQt6.QtGui import QColor, QPainter
import random
import sys

class Ui_Dialog:
    def setupUi(self, Dialog):
        Dialog.setWindowTitle("Окружности")
        Dialog.resize(600, 500)

        self.pushButton = QtWidgets.QPushButton(
            "Создать", Dialog
        )
        self.pushButton.setGeometry(260, 450, 75, 24)

class Round1(QDialog):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.ui = Ui_Dialog()
        self.ui.setupUi(self)

        self.do_paint = False
        self.rounds = []

        self.ui.pushButton.clicked.connect(self.trigger_round)

    def trigger_round(self):
        self.do_paint = True

        self.update()

    def paintEvent(self, event):
        if self.do_paint:
            d = random.randint(20, 150)
            x = random.randint(0, self.width() - d)
            y = random.randint(0, self.height() - d)
            clr = QColor(random.randrange(0, 256), random.randrange(0, 256), random.randrange(0, 256))
            self.rounds.append([d, x, y, clr])

            qp = QPainter()
            qp.begin(self)
            self.draw_round(qp)
            qp.end()
            self.do_paint = False

    def draw_round(self, qp):
        for d, x, y, clr in self.rounds:
            qp.setBrush(clr)
            qp.drawEllipse(x, y, d, d)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    res = Round1()
    res.show()
    sys.exit(app.exec())

