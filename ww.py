import sys
from PyQt6.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout


class PasswordChecker(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Проверка пароля")

        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Введите пароль")

        self.button = QPushButton("Проверить")

        self.result_label = QLabel("")

        self.button.clicked.connect(self.check_password)

        layout = QVBoxLayout()
        layout.addWidget(self.password_input)
        layout.addWidget(self.button)
        layout.addWidget(self.result_label)

        self.setLayout(layout)

    def check_password(self):
        password = self.password_input.text()

        if password == "":
            self.result_label.setText("Введите пароль")
        elif password == "12345":
            self.result_label.setText("Доступ разрешён")
        else:
            self.result_label.setText("Неверный пароль")


app = QApplication(sys.argv)
window = PasswordChecker()
window.show()
sys.exit(app.exec())