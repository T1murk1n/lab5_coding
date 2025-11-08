# from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QTextEdit,
#                              QPushButton, QLabel, QGroupBox, QSplitter,
#                              QFrame, QScrollArea, QMessageBox)  # Добавляем QMessageBox
# from PyQt5.QtCore import Qt
# from ui.widgets import ControlPanel, TextColumns
# from ui.dialogs import (DataInputDialog, MethodSelectionDialog,
#                         NoiseLevelDialog, StatisticsDialog, GraphDialog)
# from core.coding_methods import CodingMethods
# from core.statistics_manager import StatisticsManager
# from utils.helpers import calculate_error_rate, calculate_success_rate
#
#
# class MainWindow(QWidget):
#     def __init__(self):
#         super().__init__()
#         self.coding_methods = CodingMethods()
#         self.stats_manager = StatisticsManager()
#         self.current_method = None
#         self.original_text = ""
#         self.encoded_text = ""
#         self.noisy_text = ""
#         self.changed_positions = []  # Для хранения информации об измененных битах
#
#         self.init_ui()
#
#     def init_ui(self):
#         main_layout = QVBoxLayout()
#
#         # Заголовок
#         title = QLabel("Лабораторная работа №5: Исследование передачи текста по каналу с шумами")
#         title.setStyleSheet("font-size: 16pt; font-weight: bold; margin: 10px;")
#         main_layout.addWidget(title)
#
#         # Панель управления
#         self.control_panel = ControlPanel()
#         self.control_panel.data_input_clicked.connect(self.show_data_input_dialog)
#         self.control_panel.work_execution_clicked.connect(self.show_work_execution)
#         self.control_panel.results_view_clicked.connect(self.show_results_dialog)
#         main_layout.addWidget(self.control_panel)
#
#         # Три колонки с текстом
#         self.text_columns = TextColumns()
#         main_layout.addWidget(self.text_columns)
#
#         # Статус бар
#         self.status_label = QLabel("Готов к работе")
#         self.status_label.setStyleSheet("background-color: #f0f0f0; padding: 5px;")
#         main_layout.addWidget(self.status_label)
#
#         self.setLayout(main_layout)
#
#     def show_data_input_dialog(self):
#         dialog = DataInputDialog(self)
#         if dialog.exec_():
#             action, data = dialog.get_selected_action()
#             if action == "keyboard":
#                 self.original_text = data
#                 self.text_columns.set_original_text(data)
#                 self.status_label.setText("Текст введен с клавиатуры")
#             elif action == "file":
#                 self.original_text = data
#                 self.text_columns.set_original_text(data)
#                 self.status_label.setText(f"Текст загружен из файла: {len(data)} символов")
#             elif action == "add_stats":
#                 self.status_label.setText("База статистики дополнена")
#             elif action == "new_stats":
#                 self.status_label.setText("Создана новая база статистики")
#
#     def show_work_execution(self):
#         if not self.original_text:
#             self.status_label.setText("Сначала введите исходные данные!")
#             QMessageBox.warning(self, "Предупреждение", "Сначала введите исходные данные!")
#             return
#
#         # Показываем диалог выбора метода
#         method_dialog = MethodSelectionDialog(self)
#         if method_dialog.exec_():
#             self.current_method = method_dialog.get_selected_method()
#             self.status_label.setText(f"Выбран метод: {self.current_method}")
#
#             # Кодирование
#             self.encoded_text = self.encode_text(self.original_text)
#             self.text_columns.set_encoded_text(self.encoded_text)
#
#             # Диалог ввода уровня зашумленности
#             noise_dialog = NoiseLevelDialog(self)
#             if noise_dialog.exec_():
#                 p_1_to_0, p_0_to_1 = noise_dialog.get_noise_levels()
#
#                 # Добавление шума (теперь возвращает два значения)
#                 self.noisy_text, self.changed_positions = self.coding_methods.add_noise(
#                     self.encoded_text, p_1_to_0, p_0_to_1
#                 )
#
#                 # Устанавливаем текст С ПОДСВЕТКОЙ
#                 self.text_columns.set_noisy_text_with_highlight(self.noisy_text, self.changed_positions, self.current_method)
#
#                 # Декодирование
#                 decoded_text = self.decode_text(self.noisy_text)
#                 self.text_columns.set_decoded_text(decoded_text)
#
#                 # Показываем результат
#                 error_rate = calculate_error_rate(self.encoded_text, self.noisy_text)
#                 success_rate = calculate_success_rate(self.original_text, decoded_text)
#
#                 # ВОТ ЭТОГО НЕ ХВАТАЛО - ДОБАВЛЕНИЕ В СТАТИСТИКУ
#                 self.stats_manager.add_experiment(
#                     method=self.current_method,
#                     noise_1_to_0=p_1_to_0,
#                     noise_0_to_1=p_0_to_1,
#                     original_length=len(self.original_text),
#                     encoded_length=len(self.encoded_text),
#                     error_rate=error_rate,
#                     success_rate=success_rate,
#                     time_encoding=0,  # Пока не измеряем время, можно добавить позже
#                     time_decoding=0  # Пока не измеряем время, можно добавить позже
#                 )
#
#                 self.status_label.setText(
#                     f"Декодирование завершено. Метод: {self.current_method}, "
#                     f"Успешность: {success_rate:.1f}%, Ошибки: {error_rate * 100:.1f}%"
#                 )
#
#     def encode_text(self, text):
#         """Кодирование текста выбранным методом"""
#         if self.current_method == "hamming_simple":
#             return self.coding_methods.hamming_simple(text)
#         elif self.current_method == "hamming_extended":
#             return self.coding_methods.hamming_extended(text)
#         elif self.current_method == "parity_check":
#             return self.coding_methods.parity_check(text)
#         elif self.current_method == "inverse_code":
#             return self.coding_methods.inverse_code(text)
#         elif self.current_method == "fixed_weight":
#             return self.coding_methods.fixed_weight(text)
#         return ""
#
#     def decode_text(self, noisy_binary):
#         """Декодирование текста выбранным методом"""
#         if self.current_method == "hamming_simple":
#             return self.coding_methods.decode_hamming_simple(noisy_binary)
#         elif self.current_method == "hamming_extended":
#             return self.coding_methods.decode_hamming_extended(noisy_binary)
#         elif self.current_method == "parity_check":
#             return self.coding_methods.decode_parity_check(noisy_binary)
#         elif self.current_method == "inverse_code":
#             return self.coding_methods.decode_inverse_code(noisy_binary)
#         elif self.current_method == "fixed_weight":
#             return self.coding_methods.decode_fixed_weight(noisy_binary)
#         return ""
#
#     def show_results_dialog(self):
#         print("MainWindow: открытие диалога результатов")  # ОТЛАДКА
#         try:
#             dialog = StatisticsDialog(self.stats_manager, self)
#             print("MainWindow: диалог создан, выполнение")  # ОТЛАДКА
#             if dialog.exec_():
#                 action = dialog.get_selected_action()
#                 if action == "statistics":
#                     self.status_label.setText("Просмотр статистики")
#                 elif action == "graphs":
#                     print("MainWindow: открытие диалога графиков")  # ОТЛАДКА
#                     graph_dialog = GraphDialog(self.stats_manager, self)
#                     graph_dialog.exec_()
#                     self.status_label.setText("Построение графиков")
#             print("MainWindow: диалог завершен")  # ОТЛАДКА
#         except Exception as e:
#             print(f"MainWindow: ОШИБКА в show_results_dialog: {e}")  # ОТЛАДКА
#             QMessageBox.critical(self, "Ошибка", f"Произошла ошибка: {e}")

from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QTextEdit,
                             QPushButton, QLabel, QGroupBox, QSplitter,
                             QFrame, QScrollArea, QMessageBox, QFileDialog)  # Добавляем QFileDialog
from PyQt5.QtCore import Qt
from ui.widgets import ControlPanel, TextColumns
from ui.dialogs import (DataInputDialog, MethodSelectionDialog,
                        NoiseLevelDialog, StatisticsDialog, GraphDialog)
from core.coding_methods import CodingMethods
from core.statistics_manager import StatisticsManager
from utils.helpers import calculate_error_rate, calculate_success_rate


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.coding_methods = CodingMethods()
        self.stats_manager = StatisticsManager()
        self.current_method = None
        self.original_text = ""
        self.encoded_text = ""
        self.noisy_text = ""
        self.changed_positions = []  # Для хранения информации об измененных битах

        self.init_ui()

    def init_ui(self):
        main_layout = QVBoxLayout()

        # Заголовок
        title = QLabel("Лабораторная работа №5: Исследование передачи текста по каналу с шумами")
        title.setStyleSheet("font-size: 16pt; font-weight: bold; margin: 10px;")
        main_layout.addWidget(title)

        # Панель управления
        self.control_panel = ControlPanel()
        self.control_panel.data_input_clicked.connect(self.show_data_input_dialog)
        self.control_panel.work_execution_clicked.connect(self.show_work_execution)
        self.control_panel.results_view_clicked.connect(self.show_results_dialog)
        main_layout.addWidget(self.control_panel)

        # Три колонки с текстом
        self.text_columns = TextColumns()
        main_layout.addWidget(self.text_columns)

        # Статус бар
        self.status_label = QLabel("Готов к работе")
        self.status_label.setStyleSheet("background-color: #f0f0f0; padding: 5px;")
        main_layout.addWidget(self.status_label)

        self.setLayout(main_layout)

    def show_data_input_dialog(self):
        dialog = DataInputDialog(self)
        if dialog.exec_():
            action, data = dialog.get_selected_action()
            if action == "keyboard":
                self.original_text = data
                self.text_columns.set_original_text(data)
                self.status_label.setText("Текст введен с клавиатуры")
            elif action == "file":
                self.original_text = data
                self.text_columns.set_original_text(data)
                self.status_label.setText(f"Текст загружен из файла: {len(data)} символов")
            elif action == "add_stats":
                self.supplement_statistics_db()
            elif action == "new_stats":
                self.create_new_statistics_db()

    def supplement_statistics_db(self):
        """Дополнить базу статистики из файла"""
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Выберите файл базы статистики для импорта",
            "",
            "SQLite Database (*.db);;All Files (*)"
        )

        if file_path:
            success, message = self.stats_manager.import_from_file(file_path)
            if success:
                QMessageBox.information(self, "Успех", message)
                self.status_label.setText(f"База статистики дополнена: {message}")
            else:
                QMessageBox.warning(self, "Ошибка", message)
                self.status_label.setText(f"Ошибка импорта: {message}")

    def create_new_statistics_db(self):
        """Создание новой базы статистики"""
        reply = QMessageBox.question(
            self,
            "Подтверждение",
            "Вы уверены, что хотите создать новую базу статистики?\n\n"
            "Все существующие данные будут удалены!\n"
            "Будет создана резервная копия текущей базы.",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )

        if reply == QMessageBox.Yes:
            success, message = self.stats_manager.create_new_database()
            if success:
                QMessageBox.information(self, "Успех", message)
                self.status_label.setText("Создана новая база статистики")
            else:
                QMessageBox.warning(self, "Ошибка", message)
                self.status_label.setText(f"Ошибка создания базы: {message}")

    def show_work_execution(self):
        if not self.original_text:
            self.status_label.setText("Сначала введите исходные данные!")
            QMessageBox.warning(self, "Предупреждение", "Сначала введите исходные данные!")
            return

        # Показываем диалог выбора метода
        method_dialog = MethodSelectionDialog(self)
        if method_dialog.exec_():
            self.current_method = method_dialog.get_selected_method()
            self.status_label.setText(f"Выбран метод: {self.current_method}")

            # Кодирование
            self.encoded_text = self.encode_text(self.original_text)
            self.text_columns.set_encoded_text(self.encoded_text)

            # Диалог ввода уровня зашумленности
            noise_dialog = NoiseLevelDialog(self)
            if noise_dialog.exec_():
                p_1_to_0, p_0_to_1 = noise_dialog.get_noise_levels()

                # Добавление шума (теперь возвращает два значения)
                self.noisy_text, self.changed_positions = self.coding_methods.add_noise(
                    self.encoded_text, p_1_to_0, p_0_to_1
                )

                # Устанавливаем текст С ПОДСВЕТКОЙ
                self.text_columns.set_noisy_text_with_highlight(self.noisy_text, self.changed_positions,
                                                                self.current_method)

                # Декодирование
                decoded_text = self.decode_text(self.noisy_text)
                self.text_columns.set_decoded_text(decoded_text)

                # Показываем результат
                error_rate = calculate_error_rate(self.encoded_text, self.noisy_text)
                success_rate = calculate_success_rate(self.original_text, decoded_text)

                # ВОТ ЭТОГО НЕ ХВАТАЛО - ДОБАВЛЕНИЕ В СТАТИСТИКУ
                self.stats_manager.add_experiment(
                    method=self.current_method,
                    noise_1_to_0=p_1_to_0,
                    noise_0_to_1=p_0_to_1,
                    original_length=len(self.original_text),
                    encoded_length=len(self.encoded_text),
                    error_rate=error_rate,
                    success_rate=success_rate,
                    time_encoding=0,  # Пока не измеряем время, можно добавить позже
                    time_decoding=0  # Пока не измеряем время, можно добавить позже
                )

                self.status_label.setText(
                    f"Декодирование завершено. Метод: {self.current_method}, "
                    f"Успешность: {success_rate:.1f}%, Ошибки: {error_rate * 100:.1f}%"
                )

    def encode_text(self, text):
        """Кодирование текста выбранным методом"""
        if self.current_method == "hamming_simple":
            return self.coding_methods.hamming_simple(text)
        elif self.current_method == "hamming_extended":
            return self.coding_methods.hamming_extended(text)
        elif self.current_method == "parity_check":
            return self.coding_methods.parity_check(text)
        elif self.current_method == "inverse_code":
            return self.coding_methods.inverse_code(text)
        elif self.current_method == "fixed_weight":
            return self.coding_methods.fixed_weight(text)
        return ""

    def decode_text(self, noisy_binary):
        """Декодирование текста выбранным методом"""
        if self.current_method == "hamming_simple":
            return self.coding_methods.decode_hamming_simple(noisy_binary)
        elif self.current_method == "hamming_extended":
            return self.coding_methods.decode_hamming_extended(noisy_binary)
        elif self.current_method == "parity_check":
            return self.coding_methods.decode_parity_check(noisy_binary)
        elif self.current_method == "inverse_code":
            return self.coding_methods.decode_inverse_code(noisy_binary)
        elif self.current_method == "fixed_weight":
            return self.coding_methods.decode_fixed_weight(noisy_binary)
        return ""

    def show_results_dialog(self):
        print("MainWindow: открытие диалога результатов")  # ОТЛАДКА
        try:
            dialog = StatisticsDialog(self.stats_manager, self)
            print("MainWindow: диалог создан, выполнение")  # ОТЛАДКА
            if dialog.exec_():
                action = dialog.get_selected_action()
                if action == "statistics":
                    self.status_label.setText("Просмотр статистики")
                elif action == "graphs":
                    print("MainWindow: открытие диалога графиков")  # ОТЛАДКА
                    graph_dialog = GraphDialog(self.stats_manager, self)
                    graph_dialog.exec_()
                    self.status_label.setText("Построение графиков")
            print("MainWindow: диалог завершен")  # ОТЛАДКА
        except Exception as e:
            print(f"MainWindow: ОШИБКА в show_results_dialog: {e}")  # ОТЛАДКА
            QMessageBox.critical(self, "Ошибка", f"Произошла ошибка: {e}")