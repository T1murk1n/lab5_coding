from PyQt5.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QPushButton,
                             QLabel, QTextEdit, QRadioButton, QButtonGroup,
                             QGroupBox, QDoubleSpinBox, QTableWidget,
                             QTableWidgetItem, QTabWidget, QApplication, QWidget,
                             QFileDialog, QMessageBox, QListWidget)
from PyQt5.QtCore import Qt
import matplotlib.pyplot as plt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
import numpy as np
from utils.file_utils import read_file, get_sample_texts

class DataInputDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Задание данных")
        self.setModal(True)
        self.selected_action = None
        self.data = ""
        self.selected_filepath = ""
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()

        layout.addWidget(QLabel("Выберите действие:"))

        self.keyboard_radio = QRadioButton("ВВЕСТИ ДАННЫЕ С КЛАВИАТУРЫ")
        self.file_radio = QRadioButton("ОТКРЫТЬ СУЩЕСТВУЮЩИЙ ФАЙЛ")
        self.add_stats_radio = QRadioButton("ДОПОЛНИТЬ БАЗУ СТАТИСТИКИ")
        self.new_stats_radio = QRadioButton("СОЗДАТЬ НОВУЮ БАЗУ СТАТИСТИКИ")

        self.keyboard_radio.setChecked(True)

        layout.addWidget(self.keyboard_radio)
        layout.addWidget(self.file_radio)
        layout.addWidget(self.add_stats_radio)
        layout.addWidget(self.new_stats_radio)

        # Поле для ввода текста (только для клавиатуры)
        self.text_edit = QTextEdit()
        self.text_edit.setPlaceholderText("Введите текст здесь...")
        layout.addWidget(QLabel("Текст:"))
        layout.addWidget(self.text_edit)

        # Кнопка выбора файла (только для режима файла)
        self.file_selection_layout = QVBoxLayout()
        self.file_button = QPushButton("Выбрать файл...")
        self.file_button.clicked.connect(self.select_file)
        self.selected_file_label = QLabel("Файл не выбран")
        self.selected_file_label.setStyleSheet("color: gray; font-style: italic;")

        self.file_selection_layout.addWidget(self.file_button)
        self.file_selection_layout.addWidget(self.selected_file_label)

        file_widget = QWidget()
        file_widget.setLayout(self.file_selection_layout)
        layout.addWidget(file_widget)

        # Список примеров текстов (только для режима файла)
        self.sample_list_label = QLabel("Или выберите пример:")
        self.sample_list = QListWidget()
        self.sample_list.itemClicked.connect(self.on_sample_selected)

        sample_layout = QVBoxLayout()
        sample_layout.addWidget(self.sample_list_label)
        sample_layout.addWidget(self.sample_list)

        sample_widget = QWidget()
        sample_widget.setLayout(sample_layout)
        layout.addWidget(sample_widget)

        # Загружаем примеры текстов
        self.load_sample_texts()

        # Кнопки
        btn_layout = QHBoxLayout()
        ok_btn = QPushButton("OK")
        cancel_btn = QPushButton("Отмена")

        ok_btn.clicked.connect(self.accept)
        cancel_btn.clicked.connect(self.reject)

        btn_layout.addWidget(ok_btn)
        btn_layout.addWidget(cancel_btn)

        layout.addLayout(btn_layout)
        self.setLayout(layout)

        # Изначально скрываем элементы для файлов
        self.update_ui_visibility()

        # Подключаем сигналы переключения режимов
        self.keyboard_radio.toggled.connect(self.update_ui_visibility)
        self.file_radio.toggled.connect(self.update_ui_visibility)

    def update_ui_visibility(self):
        """Обновляет видимость элементов в зависимости от выбранного режима"""
        is_keyboard = self.keyboard_radio.isChecked()
        is_file = self.file_radio.isChecked()
        is_stats = self.add_stats_radio.isChecked() or self.new_stats_radio.isChecked()

        # Показываем/скрываем элементы для ввода с клавиатуры
        self.text_edit.setVisible(is_keyboard)

        # Показываем/скрываем элементы для выбора файла
        self.file_button.setVisible(is_file)
        self.selected_file_label.setVisible(is_file)
        self.sample_list_label.setVisible(is_file)
        self.sample_list.setVisible(is_file)

    def load_sample_texts(self):
        """Загрузка примеров текстов"""
        sample_texts = get_sample_texts()
        self.sample_list.clear()
        self.sample_data = sample_texts

        for sample in sample_texts:
            # Показываем имя файла и количество символов
            display_text = f"{sample['name']} ({len(sample['content'])} символов)"
            self.sample_list.addItem(display_text)

    def select_file(self):
        """Выбор файла через диалог"""
        filepath, _ = QFileDialog.getOpenFileName(
            self,
            "Выберите текстовый файл",
            "",  # Начальная директория
            "Текстовые файлы (*.txt);;Все файлы (*)"
        )

        if filepath:
            content = read_file(filepath)
            if content:
                self.data = content
                self.selected_filepath = filepath
                self.selected_file_label.setText(f"Выбран: {filepath}")
                self.selected_file_label.setStyleSheet("color: green; font-weight: bold;")

                # Показываем превью текста
                preview = content[:100] + "..." if len(content) > 100 else content
                QMessageBox.information(self, "Файл загружен",
                                        f"Файл успешно загружен!\n\n"
                                        f"Путь: {filepath}\n"
                                        f"Размер: {len(content)} символов\n\n"
                                        f"Превью:\n{preview}")
            else:
                QMessageBox.warning(self, "Ошибка", "Не удалось прочитать файл или файл пустой")

    def on_sample_selected(self, item):
        """Обработчик выбора примера текста"""
        if hasattr(self, 'sample_data'):
            index = self.sample_list.currentRow()
            if 0 <= index < len(self.sample_data):
                sample = self.sample_data[index]
                self.data = sample['content']
                self.selected_filepath = sample.get('filepath', sample['name'])
                self.selected_file_label.setText(f"Выбран пример: {sample['name']}")
                self.selected_file_label.setStyleSheet("color: blue; font-weight: bold;")

                # Показываем превью текста
                preview = sample['content'][:100] + "..." if len(sample['content']) > 100 else sample['content']
                QMessageBox.information(self, "Пример загружен",
                                        f"Загружен пример: {sample['name']}\n"
                                        f"Размер: {len(sample['content'])} символов\n\n"
                                        f"Превью:\n{preview}")

    # def accept(self):
    #     if self.keyboard_radio.isChecked():
    #         self.selected_action = "keyboard"
    #         self.data = self.text_edit.toPlainText()
    #         if not self.data.strip():
    #             QMessageBox.warning(self, "Предупреждение", "Введите текст!")
    #             return
    #
    #     elif self.file_radio.isChecked():
    #         self.selected_action = "file"
    #         if not self.data:
    #             QMessageBox.warning(self, "Предупреждение",
    #                                 "Выберите файл или пример текста!")
    #             return
    #
    #     elif self.add_stats_radio.isChecked():
    #         self.selected_action = "add_stats"
    #     elif self.new_stats_radio.isChecked():
    #         self.selected_action = "new_stats"
    #
    #     super().accept()

    # В методе accept класса DataInputDialog, добавьте:
    def accept(self):
        if self.keyboard_radio.isChecked():
            self.selected_action = "keyboard"
            self.data = self.text_edit.toPlainText()
            if not self.data.strip():
                QMessageBox.warning(self, "Предупреждение", "Введите текст!")
                return

        elif self.file_radio.isChecked():
            self.selected_action = "file"
            if not self.data:
                QMessageBox.warning(self, "Предупреждение",
                                    "Выберите файл или пример текста!")
                return

        elif self.add_stats_radio.isChecked():
            self.selected_action = "add_stats"
            # Можно добавить информативное сообщение
            QMessageBox.information(self, "Импорт статистики",
                                    "Вы выбрали дополнение базы статистики.\n"
                                    "В следующем окне выберите файл базы данных для импорта.")

        elif self.new_stats_radio.isChecked():
            self.selected_action = "new_stats"
            # Можно добавить информативное сообщение
            QMessageBox.information(self, "Новая база статистики",
                                    "Вы выбрали создание новой базы статистики.\n"
                                    "Текущие данные будут сохранены в резервную копию.")

        super().accept()

    def get_selected_action(self):
        return self.selected_action, self.data


class MethodSelectionDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Выбор метода кодирования")
        self.setModal(True)
        self.selected_method = None
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()

        layout.addWidget(QLabel("Выберите метод кодирования:"))

        self.methods_group = QButtonGroup(self)

        methods = [
            ("Простой метод Хемминга", "hamming_simple"),
            ("Расширенный метод Хемминга", "hamming_extended"),
            ("Код с проверкой на четность", "parity_check"),
            ("Инверсный код", "inverse_code"),
            ("Код фиксированного веса", "fixed_weight")
        ]

        for text, method_id in methods:
            radio = QRadioButton(text)
            radio.method_id = method_id
            self.methods_group.addButton(radio)
            layout.addWidget(radio)

        # Выбираем первый метод по умолчанию
        if methods:
            self.methods_group.buttons()[0].setChecked(True)

        # Кнопки
        btn_layout = QHBoxLayout()
        ok_btn = QPushButton("OK")
        cancel_btn = QPushButton("Отмена")

        ok_btn.clicked.connect(self.accept)
        cancel_btn.clicked.connect(self.reject)

        btn_layout.addWidget(ok_btn)
        btn_layout.addWidget(cancel_btn)

        layout.addLayout(btn_layout)
        self.setLayout(layout)

    def accept(self):
        checked_button = self.methods_group.checkedButton()
        if checked_button:
            self.selected_method = checked_button.method_id
        super().accept()

    def get_selected_method(self):
        return self.selected_method


class NoiseLevelDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Ввод уровня зашумленности")
        self.setModal(True)
        self.p_1_to_0 = 0.05
        self.p_0_to_1 = 0.05
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()

        layout.addWidget(QLabel("Задайте вероятности замен:"))

        # Вероятность 1 -> 0
        p1_layout = QHBoxLayout()
        p1_layout.addWidget(QLabel("Вероятность 1 -> 0:"))
        self.p1_spin = QDoubleSpinBox()
        self.p1_spin.setRange(0.0, 1.0)
        self.p1_spin.setSingleStep(0.01)
        self.p1_spin.setValue(0.05)
        self.p1_spin.setSuffix(" %")
        self.p1_spin.valueChanged.connect(lambda v: setattr(self, 'p_1_to_0', v / 100))
        p1_layout.addWidget(self.p1_spin)
        p1_layout.addStretch()

        # Вероятность 0 -> 1
        p2_layout = QHBoxLayout()
        p2_layout.addWidget(QLabel("Вероятность 0 -> 1:"))
        self.p2_spin = QDoubleSpinBox()
        self.p2_spin.setRange(0.0, 1.0)
        self.p2_spin.setSingleStep(0.01)
        self.p2_spin.setValue(0.05)
        self.p2_spin.setSuffix(" %")
        self.p2_spin.valueChanged.connect(lambda v: setattr(self, 'p_0_to_1', v / 100))
        p2_layout.addWidget(self.p2_spin)
        p2_layout.addStretch()

        layout.addLayout(p1_layout)
        layout.addLayout(p2_layout)

        # Кнопки
        btn_layout = QHBoxLayout()
        ok_btn = QPushButton("OK")
        cancel_btn = QPushButton("Отмена")

        ok_btn.clicked.connect(self.accept)
        cancel_btn.clicked.connect(self.reject)

        btn_layout.addWidget(ok_btn)
        btn_layout.addWidget(cancel_btn)

        layout.addLayout(btn_layout)
        self.setLayout(layout)

    def get_noise_levels(self):
        return self.p_1_to_0, self.p_0_to_1


class StatisticsDialog(QDialog):
    def __init__(self, stats_manager, parent=None):
        super().__init__(parent)
        self.stats_manager = stats_manager
        self.setWindowTitle("Просмотр результатов")
        self.setModal(True)
        self.selected_action = None
        self.init_ui()

    def init_ui(self):
        self.setFixedSize(570, 400)  # или self.resize(800, 600)

        layout = QVBoxLayout()
        layout.addWidget(QLabel("Выберите действие:"))

        self.stats_radio = QRadioButton("Просмотр статистики")
        self.graphs_radio = QRadioButton("Построение графиков")

        self.stats_radio.setChecked(True)
        layout.addWidget(self.stats_radio)
        layout.addWidget(self.graphs_radio)

        # Таблица статистики
        self.table = QTableWidget()
        self.table.setColumnCount(6)  # Увеличим количество колонок
        self.table.setHorizontalHeaderLabels([
            "Метод", "Шум 1→0 %", "Шум 0→1 %", "Успешность %",
            "Ошибки %", "Длина закод."
        ])
        self.load_statistics()
        layout.addWidget(self.table)

        # Кнопки
        btn_layout = QHBoxLayout()
        ok_btn = QPushButton("OK")
        cancel_btn = QPushButton("Отмена")

        ok_btn.clicked.connect(self.accept)
        cancel_btn.clicked.connect(self.reject)

        btn_layout.addWidget(ok_btn)
        btn_layout.addWidget(cancel_btn)

        layout.addLayout(btn_layout)
        self.setLayout(layout)

    def load_statistics(self):
        stats = self.stats_manager.get_statistics()
        self.table.setRowCount(len(stats))

        for i, stat in enumerate(stats):
            # Используем правильные ключи из базы данных
            self.table.setItem(i, 0, QTableWidgetItem(stat.get("method", "")))
            self.table.setItem(i, 1, QTableWidgetItem(f"{stat.get('noise_1_to_0', 0) * 100:.1f}"))
            self.table.setItem(i, 2, QTableWidgetItem(f"{stat.get('noise_0_to_1', 0) * 100:.1f}"))
            self.table.setItem(i, 3, QTableWidgetItem(f"{stat.get('success_rate', 0):.1f}"))
            self.table.setItem(i, 4, QTableWidgetItem(f"{stat.get('error_rate', 0) * 100:.1f}"))
            self.table.setItem(i, 5, QTableWidgetItem(str(stat.get('encoded_length', 0))))

        # Автоматическое изменение размера колонок
        self.table.resizeColumnsToContents()

    def accept(self):
        if self.stats_radio.isChecked():
            self.selected_action = "statistics"
        else:
            self.selected_action = "graphs"
        super().accept()

    def get_selected_action(self):
        return self.selected_action

class GraphDialog(QDialog):
    def __init__(self, stats_manager, parent=None):
        super().__init__(parent)
        self.stats_manager = stats_manager
        self.setWindowTitle("Построение графиков")
        self.setModal(True)
        self.setGeometry(100, 100, 1000, 700)
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()

        # Вкладки для разных графиков
        self.tabs = QTabWidget()

        # График успешности декодирования
        self.success_tab = QWidget()
        self.success_layout = QVBoxLayout()
        self.success_canvas = FigureCanvas(plt.Figure(figsize=(10, 6)))
        self.success_layout.addWidget(self.success_canvas)
        self.success_tab.setLayout(self.success_layout)

        # График избыточности
        self.redundancy_tab = QWidget()
        self.redundancy_layout = QVBoxLayout()
        self.redundancy_canvas = FigureCanvas(plt.Figure(figsize=(10, 6)))
        self.redundancy_layout.addWidget(self.redundancy_canvas)
        self.redundancy_tab.setLayout(self.redundancy_layout)

        # График эффективности
        self.efficiency_tab = QWidget()
        self.efficiency_layout = QVBoxLayout()
        self.efficiency_canvas = FigureCanvas(plt.Figure(figsize=(10, 6)))
        self.efficiency_layout.addWidget(self.efficiency_canvas)
        self.efficiency_tab.setLayout(self.efficiency_layout)

        self.tabs.addTab(self.success_tab, "Успешность декодирования")
        self.tabs.addTab(self.redundancy_tab, "Избыточность кодов")
        self.tabs.addTab(self.efficiency_tab, "Эффективность методов")

        layout.addWidget(self.tabs)

        # Кнопка обновления
        refresh_btn = QPushButton("Обновить графики")
        refresh_btn.clicked.connect(self.plot_graphs)
        layout.addWidget(refresh_btn)

        # Кнопка закрытия
        close_btn = QPushButton("Закрыть")
        close_btn.clicked.connect(self.accept)
        layout.addWidget(close_btn)

        self.setLayout(layout)
        self.plot_graphs()

    def plot_graphs(self):
        """Построение всех графиков на основе реальных данных"""
        stats = self.stats_manager.get_statistics()

        if not stats:
            self._plot_empty_graphs()
            return

        self.plot_success_graph(stats)
        self.plot_redundancy_graph(stats)
        self.plot_efficiency_graph(stats)

    def plot_success_graph(self, stats):
        """График успешности декодирования от уровня шума"""
        ax = self.success_canvas.figure.add_subplot(111)
        ax.clear()

        # Группируем данные по методам
        methods_data = {}
        for stat in stats:
            method = stat.get('method', 'Unknown')
            # Общий уровень шума
            total_noise = (stat.get('noise_1_to_0', 0) + stat.get('noise_0_to_1', 0)) * 100
            success = stat.get('success_rate', 0)

            if method not in methods_data:
                methods_data[method] = {'noise': [], 'success': []}

            methods_data[method]['noise'].append(total_noise)
            methods_data[method]['success'].append(success)

        # Сортируем и строим графики для каждого метода
        colors = ['blue', 'red', 'green', 'orange', 'purple', 'brown', 'pink', 'gray']
        markers = ['o', 's', '^', 'D', 'v', '<', '>', 'p']
        color_idx = 0

        for method, data in methods_data.items():
            if data['noise'] and data['success']:
                # Сортируем по уровню шума
                sorted_data = sorted(zip(data['noise'], data['success']))
                noise_sorted, success_sorted = zip(*sorted_data)

                ax.plot(noise_sorted, success_sorted,
                        marker=markers[color_idx % len(markers)],
                        linewidth=2, markersize=6, label=method,
                        color=colors[color_idx % len(colors)])
                color_idx += 1

        ax.set_xlabel('Общий уровень шума (%)')
        ax.set_ylabel('Успешность декодирования (%)')
        ax.set_title('Зависимость успешности декодирования от уровня шума')
        ax.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
        ax.grid(True, alpha=0.3)
        ax.set_ylim(0, 100)

        self.success_canvas.draw()

    def plot_redundancy_graph(self, stats):
        """График избыточности кодов"""
        ax = self.redundancy_canvas.figure.add_subplot(111)
        ax.clear()

        # Группируем по методам и вычисляем избыточность
        methods_redundancy = {}
        for stat in stats:
            method = stat.get('method', 'Unknown')
            original_bits = stat.get('original_length', 0) * 8  # символы → биты
            encoded_bits = stat.get('encoded_length', 0)

            if original_bits > 0:
                redundancy = ((encoded_bits - original_bits) / original_bits) * 100
            else:
                redundancy = 0

            if method not in methods_redundancy:
                methods_redundancy[method] = []

            methods_redundancy[method].append(redundancy)

        # Вычисляем среднюю избыточность для каждого метода
        methods = []
        avg_redundancy = []

        for method, redundancies in methods_redundancy.items():
            methods.append(method)
            avg_redundancy.append(sum(redundancies) / len(redundancies))

        # Если нет методов, показываем пустой график
        if not methods:
            ax.text(0.5, 0.5, 'Нет данных для построения графика',
                    ha='center', va='center', transform=ax.transAxes)
            ax.set_xticks([])
            ax.set_yticks([])
            self.redundancy_canvas.draw()
            return

        # Строим столбчатую диаграмму
        colors = plt.cm.Set3(range(len(methods)))
        bars = ax.bar(methods, avg_redundancy, color=colors, alpha=0.8)

        # Добавляем значения на столбцы
        for bar, value in zip(bars, avg_redundancy):
            ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 1,
                    f'{value:.1f}%', ha='center', va='bottom', fontweight='bold')

        ax.set_xlabel('Методы кодирования')
        ax.set_ylabel('Избыточность (%)')
        ax.set_title('Средняя избыточность методов кодирования')

        # Устанавливаем позиции тиков перед метками
        ax.set_xticks(range(len(methods)))
        ax.set_xticklabels(methods, rotation=45)

        ax.grid(True, alpha=0.3)
        self.redundancy_canvas.draw()

    def plot_efficiency_graph(self, stats):
        """График эффективности методов"""
        ax = self.efficiency_canvas.figure.add_subplot(111)
        ax.clear()

        # Группируем по методам и вычисляем эффективность
        methods_efficiency = {}
        for stat in stats:
            method = stat.get('method', 'Unknown')
            success_rate = stat.get('success_rate', 0) / 100
            original_bits = stat.get('original_length', 0) * 8
            encoded_bits = stat.get('encoded_length', 0)

            # Эффективность = (информационные биты / общие биты) * успешность
            if encoded_bits > 0:
                efficiency = (original_bits / encoded_bits) * success_rate * 100
            else:
                efficiency = 0

            if method not in methods_efficiency:
                methods_efficiency[method] = []

            methods_efficiency[method].append(efficiency)

        # Вычисляем среднюю эффективность для каждого метода
        methods = []
        avg_efficiency = []

        for method, efficiencies in methods_efficiency.items():
            methods.append(method)
            avg_efficiency.append(sum(efficiencies) / len(efficiencies))

        # Если нет методов, показываем пустой график
        if not methods:
            ax.text(0.5, 0.5, 'Нет данных для построения графика',
                    ha='center', va='center', transform=ax.transAxes)
            ax.set_xticks([])
            ax.set_yticks([])
            self.efficiency_canvas.draw()
            return

        # Строим столбчатую диаграмму
        colors = plt.cm.Pastel1(range(len(methods)))
        bars = ax.bar(methods, avg_efficiency, color=colors, alpha=0.8)

        # Добавляем значения на столбцы
        for bar, value in zip(bars, avg_efficiency):
            ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 1,
                    f'{value:.1f}%', ha='center', va='bottom', fontweight='bold')

        ax.set_xlabel('Методы кодирования')
        ax.set_ylabel('Эффективность (%)')
        ax.set_title('Эффективность методов кодирования\n(учитывает избыточность и успешность восстановления)')

        # Устанавливаем позиции тиков перед метками
        ax.set_xticks(range(len(methods)))
        ax.set_xticklabels(methods, rotation=45)

        ax.grid(True, alpha=0.3)
        ax.set_ylim(0, 100)
        self.efficiency_canvas.draw()

    def _plot_empty_graphs(self):
        """Отображение пустых графиков при отсутствии данных"""
        for canvas in [self.success_canvas, self.redundancy_canvas, self.efficiency_canvas]:
            ax = canvas.figure.add_subplot(111)
            ax.clear()
            ax.text(0.5, 0.5,
                    'Нет данных для построения графиков\n\nПроведите эксперименты с разными методами кодирования\nи уровнями шума',
                    ha='center', va='center', transform=ax.transAxes, fontsize=12)
            ax.set_xticks([])
            ax.set_yticks([])
            canvas.draw()