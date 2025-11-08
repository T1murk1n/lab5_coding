# import sqlite3
# import os
# import shutil
# from datetime import datetime
#
#
# class StatisticsManager:
#     """Менеджер статистики для хранения результатов экспериментов"""
#
#     def __init__(self):
#         self.db_path = "data/statistics.db"
#         self.init_database()
#
#     def init_database(self):
#         """Инициализация базы данных"""
#         os.makedirs('data', exist_ok=True)
#
#         conn = sqlite3.connect(self.db_path)
#         cursor = conn.cursor()
#
#         # Создание таблицы для экспериментов
#         cursor.execute('''
#             CREATE TABLE IF NOT EXISTS experiments (
#                 id INTEGER PRIMARY KEY AUTOINCREMENT,
#                 timestamp TEXT NOT NULL,
#                 method TEXT NOT NULL,
#                 noise_level_1_to_0 REAL NOT NULL,
#                 noise_level_0_to_1 REAL NOT NULL,
#                 original_length INTEGER NOT NULL,
#                 encoded_length INTEGER NOT NULL,
#                 error_rate REAL NOT NULL,
#                 success_rate REAL NOT NULL,
#                 time_encoding REAL NOT NULL,
#                 time_decoding REAL NOT NULL
#             )
#         ''')
#
#         conn.commit()
#         conn.close()
#         print("База данных статистики инициализирована")
#
#     def add_experiment(self, method, noise_1_to_0, noise_0_to_1, original_length,
#                        encoded_length, error_rate, success_rate, time_encoding, time_decoding):
#         """Добавление эксперимента в базу"""
#         conn = sqlite3.connect(self.db_path)
#         cursor = conn.cursor()
#
#         timestamp = datetime.now().isoformat()
#
#         cursor.execute('''
#             INSERT INTO experiments
#             (timestamp, method, noise_level_1_to_0, noise_level_0_to_1,
#              original_length, encoded_length, error_rate, success_rate,
#              time_encoding, time_decoding)
#             VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
#         ''', (timestamp, method, noise_1_to_0, noise_0_to_1, original_length,
#               encoded_length, error_rate, success_rate, time_encoding, time_decoding))
#
#         conn.commit()
#         conn.close()
#
#         print(f"Эксперимент добавлен в статистику: {method}, шум=({noise_1_to_0}, {noise_0_to_1})")
#
#     def get_statistics(self, method=None):
#         """Получение статистики"""
#         print(f"StatisticsManager: получение статистики для метода: {method}")  # ОТЛАДКА
#
#         conn = sqlite3.connect(self.db_path)
#         cursor = conn.cursor()
#
#         try:
#             if method:
#                 cursor.execute('''
#                     SELECT timestamp, method, noise_level_1_to_0, noise_level_0_to_1,
#                            original_length, encoded_length, error_rate, success_rate,
#                            time_encoding, time_decoding
#                     FROM experiments
#                     WHERE method = ?
#                     ORDER BY timestamp
#                 ''', (method,))
#             else:
#                 cursor.execute('''
#                     SELECT timestamp, method, noise_level_1_to_0, noise_level_0_to_1,
#                            original_length, encoded_length, error_rate, success_rate,
#                            time_encoding, time_decoding
#                     FROM experiments
#                     ORDER BY timestamp
#                 ''')
#
#             results = []
#             rows = cursor.fetchall()
#             print(f"StatisticsManager: найдено {len(rows)} записей в базе")  # ОТЛАДКА
#
#             for i, row in enumerate(rows):
#                 print(f"StatisticsManager: обработка строки {i}: {row}")  # ОТЛАДКА
#                 results.append({
#                     'timestamp': row[0],
#                     'method': row[1],
#                     'noise_1_to_0': row[2],
#                     'noise_0_to_1': row[3],
#                     'original_length': row[4],
#                     'encoded_length': row[5],
#                     'error_rate': row[6],
#                     'success_rate': row[7],
#                     'time_encoding': row[8],
#                     'time_decoding': row[9]
#                 })
#
#             conn.close()
#             return results
#
#         except Exception as e:
#             print(f"StatisticsManager: ОШИБКА при получении статистики: {e}")  # ОТЛАДКА
#             conn.close()
#             return []
#
#     def create_new_database(self):
#         """Создание новой базы статистики"""
#         if os.path.exists(self.db_path):
#             os.remove(self.db_path)
#         self.init_database()
#         print("Создана новая база статистики")
#
#     def clear_statistics(self):
#         """Очистка статистики"""
#         conn = sqlite3.connect(self.db_path)
#         cursor = conn.cursor()
#
#         cursor.execute('DELETE FROM experiments')
#         conn.commit()
#         conn.close()
#
#         print("Статистика очищена")
#
#     def get_methods_comparison(self):
#         """Получение сравнения методов для построения графиков"""
#         conn = sqlite3.connect(self.db_path)
#         cursor = conn.cursor()
#
#         cursor.execute('''
#             SELECT method,
#                    AVG(noise_level_1_to_0 + noise_level_0_to_1) as avg_noise,
#                    AVG(success_rate) as avg_success,
#                    AVG(error_rate) as avg_error,
#                    AVG(time_encoding) as avg_time_enc,
#                    AVG(time_decoding) as avg_time_dec
#             FROM experiments
#             GROUP BY method
#         ''')
#
#         comparison = []
#         for row in cursor.fetchall():
#             comparison.append({
#                 'method': row[0],
#                 'avg_noise': row[1],
#                 'avg_success': row[2],
#                 'avg_error': row[3],
#                 'avg_time_enc': row[4],
#                 'avg_time_dec': row[5]
#             })
#
#         conn.close()
#         return comparison


import sqlite3
import os
import shutil
from datetime import datetime


class StatisticsManager:
    """Менеджер статистики для хранения результатов экспериментов"""

    def __init__(self):
        self.db_path = "data/statistics.db"
        self.init_database()

    def init_database(self):
        """Инициализация базы данных"""
        os.makedirs('data', exist_ok=True)

        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        # Создание таблицы для экспериментов
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS experiments (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT NOT NULL,
                method TEXT NOT NULL,
                noise_level_1_to_0 REAL NOT NULL,
                noise_level_0_to_1 REAL NOT NULL,
                original_length INTEGER NOT NULL,
                encoded_length INTEGER NOT NULL,
                error_rate REAL NOT NULL,
                success_rate REAL NOT NULL,
                time_encoding REAL NOT NULL,
                time_decoding REAL NOT NULL
            )
        ''')

        conn.commit()
        conn.close()
        print("База данных статистики инициализирована")

    def add_experiment(self, method, noise_1_to_0, noise_0_to_1, original_length,
                       encoded_length, error_rate, success_rate, time_encoding, time_decoding):
        """Добавление эксперимента в базу"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        timestamp = datetime.now().isoformat()

        cursor.execute('''
            INSERT INTO experiments 
            (timestamp, method, noise_level_1_to_0, noise_level_0_to_1, 
             original_length, encoded_length, error_rate, success_rate, 
             time_encoding, time_decoding)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (timestamp, method, noise_1_to_0, noise_0_to_1, original_length,
              encoded_length, error_rate, success_rate, time_encoding, time_decoding))

        conn.commit()
        conn.close()

        print(f"Эксперимент добавлен в статистику: {method}, шум=({noise_1_to_0}, {noise_0_to_1})")

    def get_statistics(self, method=None):
        """Получение статистики"""
        print(f"StatisticsManager: получение статистики для метода: {method}")  # ОТЛАДКА

        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        try:
            if method:
                cursor.execute('''
                    SELECT timestamp, method, noise_level_1_to_0, noise_level_0_to_1,
                           original_length, encoded_length, error_rate, success_rate,
                           time_encoding, time_decoding
                    FROM experiments 
                    WHERE method = ?
                    ORDER BY timestamp
                ''', (method,))
            else:
                cursor.execute('''
                    SELECT timestamp, method, noise_level_1_to_0, noise_level_0_to_1,
                           original_length, encoded_length, error_rate, success_rate,
                           time_encoding, time_decoding
                    FROM experiments 
                    ORDER BY timestamp
                ''')

            results = []
            rows = cursor.fetchall()
            print(f"StatisticsManager: найдено {len(rows)} записей в базе")  # ОТЛАДКА

            for i, row in enumerate(rows):
                print(f"StatisticsManager: обработка строки {i}: {row}")  # ОТЛАДКА
                results.append({
                    'timestamp': row[0],
                    'method': row[1],
                    'noise_1_to_0': row[2],
                    'noise_0_to_1': row[3],
                    'original_length': row[4],
                    'encoded_length': row[5],
                    'error_rate': row[6],
                    'success_rate': row[7],
                    'time_encoding': row[8],
                    'time_decoding': row[9]
                })

            conn.close()
            return results

        except Exception as e:
            print(f"StatisticsManager: ОШИБКА при получении статистики: {e}")  # ОТЛАДКА
            conn.close()
            return []

    def create_new_database(self):
        """Создание новой базы статистики"""
        try:
            # Создаем резервную копию старой базы
            backup_path = f"data/statistics_backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}.db"
            if os.path.exists(self.db_path):
                shutil.copy2(self.db_path, backup_path)
                print(f"Создана резервная копия: {backup_path}")

            # Удаляем старую базу и создаем новую
            if os.path.exists(self.db_path):
                os.remove(self.db_path)

            self.init_database()
            print("Создана новая база статистики")
            return True, f"Новая база создана. Резервная копия: {os.path.basename(backup_path)}"
        except Exception as e:
            print(f"Ошибка при создании новой базы: {e}")
            return False, f"Ошибка: {str(e)}"

    def clear_statistics(self):
        """Очистка статистики"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        cursor.execute('DELETE FROM experiments')
        conn.commit()
        conn.close()

        print("Статистика очищена")

    def import_from_file(self, file_path):
        """Импорт данных из другой базы SQLite"""
        try:
            if not os.path.exists(file_path):
                return False, "Файл не найден"

            # Проверяем, что файл является SQLite базой
            try:
                test_conn = sqlite3.connect(file_path)
                test_cursor = test_conn.cursor()
                test_cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='experiments'")
                if not test_cursor.fetchone():
                    return False, "Файл не содержит таблицу experiments"
                test_conn.close()
            except sqlite3.Error:
                return False, "Файл не является корректной SQLite базой данных"

            # Импортируем данные
            imported_count = 0
            with sqlite3.connect(file_path) as source_conn:
                source_cursor = source_conn.cursor()
                source_cursor.execute('''
                    SELECT timestamp, method, noise_level_1_to_0, noise_level_0_to_1,
                           original_length, encoded_length, error_rate, success_rate,
                           time_encoding, time_decoding
                    FROM experiments
                ''')
                rows = source_cursor.fetchall()

                with sqlite3.connect(self.db_path) as dest_conn:
                    dest_cursor = dest_conn.cursor()
                    for row in rows:
                        try:
                            dest_cursor.execute('''
                                INSERT OR IGNORE INTO experiments 
                                (timestamp, method, noise_level_1_to_0, noise_level_0_to_1,
                                 original_length, encoded_length, error_rate, success_rate,
                                 time_encoding, time_decoding)
                                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                            ''', row)
                            imported_count += 1
                        except sqlite3.IntegrityError:
                            # Пропускаем дубликаты
                            continue
                    dest_conn.commit()

            print(f"Импортировано {imported_count} записей из {file_path}")
            return True, f"Успешно импортировано {imported_count} записей"

        except Exception as e:
            print(f"Ошибка импорта: {e}")
            return False, f"Ошибка импорта: {str(e)}"

    def get_methods_comparison(self):
        """Получение сравнения методов для построения графиков"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        cursor.execute('''
            SELECT method, 
                   AVG(noise_level_1_to_0 + noise_level_0_to_1) as avg_noise,
                   AVG(success_rate) as avg_success,
                   AVG(error_rate) as avg_error,
                   AVG(time_encoding) as avg_time_enc,
                   AVG(time_decoding) as avg_time_dec
            FROM experiments 
            GROUP BY method
        ''')

        comparison = []
        for row in cursor.fetchall():
            comparison.append({
                'method': row[0],
                'avg_noise': row[1],
                'avg_success': row[2],
                'avg_error': row[3],
                'avg_time_enc': row[4],
                'avg_time_dec': row[5]
            })

        conn.close()
        return comparison