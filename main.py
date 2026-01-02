import sys

from PyQt6.QtCore import QTimer, QObject, pyqtSignal
from PyQt6.QtWidgets import QMainWindow, QApplication, QLabel, QLineEdit, QPushButton, QVBoxLayout, QWidget
from PyQt6.QtCore import Qt
from time import strftime, localtime

raw_text = "Lorem ipsum dolor sit amet, consectetur adipiscing elit. Phasellus finibus dolor et nunc tincidunt molestie. Donec quis ante cursus, malesuada eros eu, ultricies erat. Quisque molestie lobortis ligula sed malesuada. Sed tortor tortor, accumsan sagittis justo ut, pretium mattis metus. Donec viverra justo eu ipsum mollis mollis. Nullam non fermentum arcu. Nullam velit augue, elementum vel quam vitae, mattis porttitor tortor. Nullam id erat nisi. Nunc dolor nibh, aliquam sed ligula sit amet, pulvinar venenatis nunc. Morbi sed ultricies lacus. Ut venenatis leo vitae purus vestibulum laoreet. Pellentesque habitant morbi tristique senectus et netus et malesuada fames ac turpis egestas."


class TextWindow(QMainWindow):
    def __init__(self, ws, text):
        super().__init__()
        self.setWindowTitle("Text Window")

        self.delay = 1000 * 60 / ws
        self.timer = QTimer()
        self.timer.setInterval(int(self.delay))
        self.timer.timeout.connect(self.change_word)

        self.words = iter(text.split())
        self.text_box = QLabel(text=next(self.words))

        self.text_box.setAlignment(
            Qt.AlignmentFlag.AlignHCenter | Qt.AlignmentFlag.AlignVCenter
        )

        self.setCentralWidget(self.text_box)

        self.timer.start()

    def change_word(self):
        print("ping")
        self.text_box.setText(next(self.words))        


class HomeWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Home Page")

        layout = QVBoxLayout()

        header = QLabel("Welcome to Johns Super Cool Reading Software")

        ws = QLineEdit()
        ws.setMaxLength(10)
        ws.setPlaceholderText("Words Per Minute")
        ws.textEdited.connect(self.text_edited)

        sb = QPushButton(text="Start!")
        sb.clicked.connect(self.launch)

        layout.addWidget(header)
        layout.addWidget(ws)
        layout.addWidget(sb)

        test = QWidget()
        test.setLayout(layout)
        self.setCentralWidget(test)


    def text_edited(self, s):
        try:
            self.word_speed = float(s)
        except:
            pass

    def launch(self):
        print("launch")
        self.text_window = TextWindow(self.word_speed, raw_text)
        self.text_window.show()


app = QApplication(sys.argv)
window = HomeWindow()
window.show()
app.exec()
