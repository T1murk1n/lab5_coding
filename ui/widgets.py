from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QTextEdit,
                             QPushButton, QLabel, QGroupBox, QFrame)
from PyQt5.QtCore import pyqtSignal


class ControlPanel(QWidget):
    data_input_clicked = pyqtSignal()
    work_execution_clicked = pyqtSignal()
    results_view_clicked = pyqtSignal()

    def __init__(self):
        super().__init__()
        self.init_ui()

    def init_ui(self):
        layout = QHBoxLayout()

        # Кнопка задания данных
        self.data_btn = QPushButton("ЗАДАНИЕ ДАННЫХ")
        self.data_btn.setStyleSheet("QPushButton { font-weight: bold; padding: 10px; }")
        self.data_btn.clicked.connect(self.data_input_clicked.emit)

        # Кнопка выполнения работы
        self.work_btn = QPushButton("ВЫПОЛНЕНИЕ РАБОТЫ")
        self.work_btn.setStyleSheet("QPushButton { font-weight: bold; padding: 10px; }")
        self.work_btn.clicked.connect(self.work_execution_clicked.emit)

        # Кнопка просмотра результатов
        self.results_btn = QPushButton("ПРОСМОТР РЕЗУЛЬТАТОВ")
        self.results_btn.setStyleSheet("QPushButton { font-weight: bold; padding: 10px; }")
        self.results_btn.clicked.connect(self.results_view_clicked.emit)

        layout.addWidget(self.data_btn)
        layout.addWidget(self.work_btn)
        layout.addWidget(self.results_btn)

        self.setLayout(layout)


class TextColumns(QWidget):
    def __init__(self):
        super().__init__()
        self.init_ui()

    def init_ui(self):
        layout = QHBoxLayout()

        # Колонка 1: Исходный текст
        col1 = QVBoxLayout()
        col1_label = QLabel("Исходный текст")
        col1_label.setStyleSheet("font-weight: bold; background-color: #e6f3ff; padding: 5px;")
        self.original_text = QTextEdit()
        self.original_text.setPlaceholderText("Исходный текст появится здесь...")
        col1.addWidget(col1_label)
        col1.addWidget(self.original_text)

        # Колонка 2: Закодированный текст
        col2 = QVBoxLayout()
        col2_label = QLabel("Закодированный текст (двоичный)")
        col2_label.setStyleSheet("font-weight: bold; background-color: #e6ffe6; padding: 5px;")
        self.encoded_text = QTextEdit()
        self.encoded_text.setPlaceholderText("Закодированный текст появится здесь...")
        col2.addWidget(col2_label)
        col2.addWidget(self.encoded_text)

        # Колонка 3: Зашумленный и декодированный текст
        col3 = QVBoxLayout()
        col3_label = QLabel("Зашумленный и декодированный текст")
        col3_label.setStyleSheet("font-weight: bold; background-color: #ffe6e6; padding: 5px;")
        self.noisy_text = QTextEdit()
        self.noisy_text.setPlaceholderText("Зашумленный текст появится здесь...")
        self.decoded_text = QTextEdit()
        self.decoded_text.setPlaceholderText("Декодированный текст появится здесь...")
        col3.addWidget(col3_label)
        col3.addWidget(self.noisy_text)
        col3.addWidget(QLabel("Декодированный текст:"))
        col3.addWidget(self.decoded_text)

        layout.addLayout(col1)
        layout.addLayout(col2)
        layout.addLayout(col3)

        self.setLayout(layout)

    def set_original_text(self, text):
        self.original_text.setText(text)

    def set_encoded_text(self, text):
        self.encoded_text.setText(text)

    def set_noisy_text(self, text):
        self.noisy_text.setText(text)

    def set_decoded_text(self, text):
        self.decoded_text.setText(text)

    # ДОБАВЛЯЕМ НОВЫЙ МЕТОД ДЛЯ ПОДСВЕТКИ
    def set_noisy_text_with_highlight(self, binary_text, changed_positions, method_name=None):
        # """Устанавливает зашумленный текст с подсветкой измененных битов"""
        # from utils.helpers import create_highlighted_binary
        #
        # # Определяем размер блока в зависимости от метода
        # block_size = 7  # По умолчанию для Хемминга
        # if method_name == "parity_check":
        #     block_size = 9  # 8 данных + 1 бит четности
        # elif method_name == "hamming_simple":
        #     block_size = 7
        #
        # if changed_positions:
        #     html_text = create_highlighted_binary(binary_text, changed_positions)
        #     # Добавляем заголовок с информацией об ошибках
        #     html_with_header = f"""
        #     <div style="margin-bottom: 10px; color: #666;">
        #         <b>Изменено битов:</b> {len(changed_positions)}
        #         ({len(changed_positions) / len(binary_text) * 100:.2f}%)<br>
        #         <span style="background-color: #ffcccc; color: red; font-weight: bold;">■</span> - измененные биты
        #     </div>
        #     <div style="font-family: monospace; font-size: 12px; line-height: 1.4;">
        #         {html_text}
        #     </div>
        #     """
        #     self.noisy_text.setHtml(html_with_header)
        # else:
        #     # Если нет изменений, показываем обычный текст
        #     formatted_text = ""
        #     for i in range(0, len(binary_text), 8):
        #         if i + 8 <= len(binary_text):
        #             formatted_text += binary_text[i:i + 8] + " "
        #     self.noisy_text.setText(formatted_text.strip())
        """Устанавливает зашумленный текст с подсветкой и правильным форматированием"""
        from utils.helpers import format_binary_by_method

        if changed_positions:
            html_text = format_binary_by_method(binary_text, method_name, changed_positions)

            # Определяем размер блока для отображения в заголовке
            block_sizes = {
                "hamming_simple": 7,
                "hamming_extended": 8,  # РАСШИРЕННЫЙ ХЕММИНГ - 8 бит
                "parity_check": 9,
                "inverse_code": 16,
                "fixed_weight": 6
            }
            block_size = block_sizes.get(method_name, 8)

            # Добавляем заголовок с информацией об ошибках
            html_with_header = f"""
                <div style="margin-bottom: 10px; color: #666;">
                    <b>Изменено битов:</b> {len(changed_positions)} 
                    ({len(changed_positions) / len(binary_text) * 100:.2f}%)<br>
                    <b>Размер блока:</b> {block_size} бит<br>
                    <span style="background-color: #ffcccc; color: red; font-weight: bold;">■</span> - измененные биты
                </div>
                <div style="font-family: monospace; font-size: 12px; line-height: 1.4;">
                    {html_text}
                </div>
                """
            self.noisy_text.setHtml(html_with_header)
        else:
            # Если нет изменений, показываем обычный текст с правильным форматированием
            formatted_text = format_binary_by_method(binary_text, method_name)
            self.noisy_text.setText(formatted_text)
