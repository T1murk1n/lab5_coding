from PyQt5.QtWidgets import QMainWindow, QVBoxLayout, QHBoxLayout, QWidget, QTextEdit, QPushButton, QLabel, QGroupBox
from PyQt5.QtCore import Qt
from ui.main_window import MainWindow


class CodingApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Лабораторная работа №5 - Исследование передачи текста по каналу с шумами")
        self.setGeometry(100, 100, 1400, 800)

        self.main_window = MainWindow()
        self.setCentralWidget(self.main_window)

        print("Приложение инициализировано")