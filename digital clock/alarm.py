import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout
from PyQt5.QtCore import QTimer,QTime,Qt

class DijitalSaat(QWidget):
    def __init__(self):
        super().__init__()
        self.zaman_lab = QLabel(self)
        self.zamanlay = QTimer(self)
        self.initUI()
    def initUI(self):
        self.setWindowTitle("Dijital Saat")
        self.setGeometry(600,400,300,100)

        vbox = QVBoxLayout()
        vbox.addWidget(self.zaman_lab)
        self.setLayout(vbox)

        self.zaman_lab.setAlignment(Qt.AlignCenter)

        self.zaman_lab.setStyleSheet("font-size: 130px;"
                                    "font-family: Arial;"
                                    "color:   #7d2d2d;"
                                                           )
        
        self.setStyleSheet("background-color: black;")

        self.setStyleSheet("window-color: black;")

        self.zamanlay.timeout.connect(self.update_zaman)
        self.zamanlay.start(1000)
        self.update_zaman()

    def update_zaman(self):

        suanki_zaman = QTime.currentTime().toString("hh:mm:ss")
        self.zaman_lab.setText(suanki_zaman)
if __name__ == "__main__":
    appl = QApplication(sys.argv)
    saat = DijitalSaat()
    saat.show()
    sys.exit(appl.exec_())