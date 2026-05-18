from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
    QComboBox,
    QListWidget
)

from PySide6.QtGui import QPixmap
from PySide6.QtCore import Qt

from logic.qr_generator import generate_qr_code, format_qr_text


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.dark_mode = True

        self.setWindowTitle("QR Code Generator")
        self.resize(420, 600)

        self.title = QLabel("QR Code Generator")
        self.title.setAlignment(Qt.AlignCenter)

        self.mode_button = QPushButton("☀")
        self.mode_button.setFixedSize(35, 35)
        self.mode_button.clicked.connect(self.change_mode)

        top_layout = QHBoxLayout()
        top_layout.addStretch()
        top_layout.addWidget(self.title)
        top_layout.addStretch()
        top_layout.addWidget(self.mode_button)

        self.type_box = QComboBox()
        self.type_box.addItems(["Text", "Website", "Email", "Phone", "WiFi"])
        self.type_box.currentTextChanged.connect(self.generate_qr)

        self.input_box = QLineEdit()
        self.input_box.setPlaceholderText("Enter text, link, email, or phone")
        self.input_box.textChanged.connect(self.generate_qr)
        self.input_box.returnPressed.connect(self.add_to_history)

        self.qr_label = QLabel("QR will appear here")
        self.qr_label.setAlignment(Qt.AlignCenter)

        self.history_title = QLabel("History")
        self.history = QListWidget()

        layout = QVBoxLayout()
        layout.addLayout(top_layout)
        layout.addWidget(self.type_box)
        layout.addWidget(self.input_box)
        layout.addWidget(self.qr_label)
        layout.addWidget(self.history_title)
        layout.addWidget(self.history)

        self.setLayout(layout)

        self.apply_dark_style()

    def generate_qr(self):
        text = self.input_box.text()

        if text == "":
            self.qr_label.setText("QR will appear here")
            return

        qr_type = self.type_box.currentText()
        final_text = format_qr_text(qr_type, text)

        path = generate_qr_code(final_text)
        pixmap = QPixmap(path)

        self.qr_label.setPixmap(
            pixmap.scaled(200, 200, Qt.KeepAspectRatio)
        )

    def add_to_history(self):
        text = self.input_box.text()

        if text == "":
            return

        qr_type = self.type_box.currentText()
        self.history.addItem(qr_type + ": " + text)

    def change_mode(self):
        if self.dark_mode:
            self.apply_light_style()
            self.mode_button.setText("🌙")
            self.dark_mode = False
        else:
            self.apply_dark_style()
            self.mode_button.setText("☀")
            self.dark_mode = True

    def apply_dark_style(self):
        self.setStyleSheet("""
            QWidget {
                background-color: #2b2b2b;
                color: white;
                font-size: 16px;
            }

            QLineEdit, QComboBox, QListWidget {
                padding: 8px;
                background-color: white;
                color: black;
            }

            QPushButton {
                padding: 10px;
                background-color: lightblue;
                color: black;
            }
        """)

    def apply_light_style(self):
        self.setStyleSheet("""
            QWidget {
                background-color: white;
                color: black;
                font-size: 16px;
            }

            QLineEdit, QComboBox, QListWidget {
                padding: 8px;
                background-color: #f0f0f0;
                color: black;
            }

            QPushButton {
                padding: 10px;
                background-color: #4da3ff;
                color: white;
            }
        """)