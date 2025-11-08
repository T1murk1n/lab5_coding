import sys
import os
from PyQt5.QtWidgets import QApplication
from core.app import CodingApp


def main():
    # Создаем папки если их нет
    os.makedirs('data/sample_texts', exist_ok=True)

    # Создаем пример текстового файла если его нет
    sample_file = "data/sample_texts/sample.txt"
    if not os.path.exists(sample_file):
        with open(sample_file, 'w', encoding='utf-8') as f:
            f.write("""Это пример текста для лабораторной работы.""")

    app = QApplication(sys.argv)
    window = CodingApp()
    window.show()
    sys.exit(app.exec_())


if __name__ == '__main__':
    main()