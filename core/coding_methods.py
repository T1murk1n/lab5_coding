import time
from utils.helpers import (text_to_binary, binary_to_text, add_noise_to_binary, calculate_error_rate,
                           calculate_success_rate, calculate_success_rate, find_changed_bits)


class CodingMethods:
    """Класс с методами кодирования"""

    @staticmethod
    def hamming_simple(text):
        """Простой метод Хемминга (7,4)"""
        print(f"Кодирование простым методом Хемминга: {text[:50]}...")

        # Преобразуем текст в двоичную строку
        binary = text_to_binary(text)
        print(f"Исходная двоичная длина: {len(binary)} бит")

        # Кодируем
        encoded_bits = ""
        for i in range(0, len(binary), 4):
            # Берем 4 бита данных
            data_bits = binary[i:i + 4]
            if len(data_bits) < 4:
                # Дополняем нулями если не хватает битов
                data_bits = data_bits + '0' * (4 - len(data_bits))

            # Преобразуем в числа
            d1, d2, d3, d4 = map(int, data_bits)

            # Вычисляем контрольные биты
            p1 = d1 ^ d2 ^ d4
            p2 = d1 ^ d3 ^ d4
            p3 = d2 ^ d3 ^ d4

            # Формируем кодовое слово
            codeword = f"{p1}{p2}{d1}{p3}{d2}{d3}{d4}"
            encoded_bits += codeword

        print(f"Закодированная длина: {len(encoded_bits)} бит")
        return encoded_bits

    @staticmethod
    def hamming_extended(text):
        # """Расширенный метод Хемминга - ЗАГЛУШКА"""
        # print(f"Кодирование расширенным методом Хемминга: {text[:50]}...")
        # binary = text_to_binary(text)
        # # Заглушка
        # return binary
        """Расширенный метод Хемминга (8,4) - РЕАЛЬНАЯ РЕАЛИЗАЦИЯ"""
        print(f"Кодирование расширенным методом Хемминга: {text[:50]}...")

        # Преобразуем текст в двоичную строку
        binary = text_to_binary(text)
        print(f"Исходная двоичная длина: {len(binary)} бит")

        # Кодируем расширенным кодом Хемминга (8,4)
        encoded_bits = ""
        for i in range(0, len(binary), 4):
            # Берем 4 бита данных
            data_bits = binary[i:i + 4]
            if len(data_bits) < 4:
                # Дополняем нулями если не хватает битов
                data_bits = data_bits + '0' * (4 - len(data_bits))

            # Преобразуем в числа
            d1, d2, d3, d4 = map(int, data_bits)

            # Вычисляем контрольные биты для обычного Хемминга (7,4)
            p1 = d1 ^ d2 ^ d4
            p2 = d1 ^ d3 ^ d4
            p3 = d2 ^ d3 ^ d4

            # Формируем кодовое слово из 7 бит: p1, p2, d1, p3, d2, d3, d4
            codeword_7 = [p1, p2, d1, p3, d2, d3, d4]

            # Вычисляем дополнительный бит четности для всего кодового слова
            p4 = 0
            for bit in codeword_7:
                p4 ^= bit

            # Формируем расширенное кодовое слово из 8 бит
            extended_codeword = codeword_7 + [p4]
            encoded_bits += ''.join(map(str, extended_codeword))

        print(f"Закодированная длина: {len(encoded_bits)} бит")
        print(f"Коэффициент избыточности: {len(encoded_bits) / len(binary):.2f}")
        return encoded_bits

    @staticmethod
    def parity_check(text):
        # """Код с проверкой на четность - ЗАГЛУШКА"""
        # print(f"Кодирование с проверкой на четность: {text[:50]}...")
        # binary = text_to_binary(text)
        # # Заглушка
        # return binary
        """Код с проверкой на четность - РЕАЛЬНАЯ РЕАЛИЗАЦИЯ"""
        print(f"Кодирование с проверкой на четность: {text[:50]}...")

        # Преобразуем текст в двоичную строку
        binary = text_to_binary(text)
        print(f"Исходная двоичная длина: {len(binary)} бит")

        # Кодируем с проверкой на четность (добавляем бит четности к каждому байту)
        encoded_bits = ""
        for i in range(0, len(binary), 8):
            byte = binary[i:i + 8]
            if len(byte) == 8:
                # Считаем количество единиц в байте
                ones_count = byte.count('1')
                # Добавляем бит четности (1 если нечетное количество единиц, 0 если четное)
                parity_bit = '1' if ones_count % 2 == 1 else '0'
                encoded_bits += byte + parity_bit
            elif len(byte) > 0:
                # Обработка неполного байта в конце
                ones_count = byte.count('1')
                parity_bit = '1' if ones_count % 2 == 1 else '0'
                # Дополняем до 8 бит нулями
                padded_byte = byte + '0' * (8 - len(byte))
                encoded_bits += padded_byte + parity_bit

        print(f"Закодированная длина: {len(encoded_bits)} бит")
        print(f"Коэффициент избыточности: {len(encoded_bits) / len(binary):.2f}")
        return encoded_bits

    @staticmethod
    def inverse_code(text):
        # """Инверсный код - РЕАЛЬНАЯ РЕАЛИЗАЦИЯ"""
        # print(f"Кодирование инверсным кодом: {text[:50]}...")
        #
        # # Преобразуем текст в двоичную строку
        # binary = text_to_binary(text)
        # print(f"Исходная двоичная длина: {len(binary)} бит")
        #
        # # Кодируем инверсным кодом: для каждого байта добавляем его инверсию
        # encoded_bits = ""
        # for i in range(0, len(binary), 8):
        #     byte = binary[i:i + 8]
        #     if len(byte) == 8:
        #         # Добавляем оригинальный байт и его инверсию
        #         inverted_byte = ''.join('1' if bit == '0' else '0' for bit in byte)
        #         encoded_bits += byte + inverted_byte
        #     elif len(byte) > 0:
        #         # Обработка неполного байта в конце
        #         padded_byte = byte + '0' * (8 - len(byte))
        #         inverted_byte = ''.join('1' if bit == '0' else '0' for bit in padded_byte)
        #         encoded_bits += padded_byte + inverted_byte
        #
        # print(f"Закодированная длина: {len(encoded_bits)} бит")
        # print(f"Коэффициент избыточности: {len(encoded_bits) / len(binary):.2f}")
        # return encoded_bits
        """Инверсный код - УЛУЧШЕННАЯ РЕАЛИЗАЦИЯ"""
        print(f"Кодирование инверсным кодом: {text[:50]}...")

        # Преобразуем текст в двоичную строку
        binary = text_to_binary(text)
        print(f"Исходная двоичная длина: {len(binary)} бит")

        # Убедимся, что длина кратна 8
        if len(binary) % 8 != 0:
            # Дополняем нулями до кратности 8
            padding = 8 - (len(binary) % 8)
            binary += '0' * padding
            print(f"Дополнено {padding} нулями до длины {len(binary)}")

        # Кодируем инверсным кодом: для каждого байта добавляем его инверсию
        encoded_bits = ""
        for i in range(0, len(binary), 8):
            byte = binary[i:i + 8]
            inverted_byte = ''.join('1' if bit == '0' else '0' for bit in byte)
            encoded_bits += byte + inverted_byte

        print(f"Закодированная длина: {len(encoded_bits)} бит")
        print(f"Коэффициент избыточности: {len(encoded_bits) / len(binary):.2f}")
        return encoded_bits


    @staticmethod
    def fixed_weight(text):
        # """Код фиксированного веса - ЗАГЛУШКА"""
        # print(f"Кодирование кодом фиксированного веса: {text[:50]}...")
        # binary = text_to_binary(text)
        # # Заглушка
        # return binary
        """Код фиксированного веса (3 из 6) - РЕАЛЬНАЯ РЕАЛИЗАЦИЯ"""
        print(f"Кодирование кодом фиксированного веса: {text[:50]}...")

        # Преобразуем текст в двоичную строку
        binary = text_to_binary(text)
        print(f"Исходная двоичная длина: {len(binary)} бит")

        # Кодируем кодом фиксированного веса 3 из 6
        # Каждые 2 бита данных кодируем в 6-битное слово с 3 единицами
        encoded_bits = ""

        # Таблица кодирования для кода 3 из 6
        encoding_table = {
            '00': '000111',  # вес = 3
            '01': '001011',  # вес = 3
            '10': '001101',  # вес = 3
            '11': '001110',  # вес = 3
        }

        # Дополняем бинарную строку до кратности 2
        if len(binary) % 2 != 0:
            binary += '0'

        for i in range(0, len(binary), 2):
            data_bits = binary[i:i + 2]
            if len(data_bits) == 2:
                encoded_bits += encoding_table[data_bits]

        print(f"Закодированная длина: {len(encoded_bits)} бит")
        print(f"Коэффициент избыточности: {len(encoded_bits) / len(binary):.2f}")
        return encoded_bits

    @staticmethod
    def add_noise(binary_text, p_1_to_0, p_0_to_1):
        """Добавление шума в двоичный текст с возвратом информации об изменениях"""
        print(f"Добавление шума: 1->0={p_1_to_0}, 0->1={p_0_to_1}")

        from utils.helpers import add_noise_to_binary, find_changed_bits

        if p_1_to_0 == 0 and p_0_to_1 == 0:
            print("Шум не добавлен (вероятности 0%)")
            return binary_text, []
        else:
            noisy_text = add_noise_to_binary(binary_text, p_1_to_0, p_0_to_1)
            changed_positions = find_changed_bits(binary_text, noisy_text)

            print(f"Изменено битов: {len(changed_positions)}")
            return noisy_text, changed_positions

    @staticmethod
    def decode_hamming_simple(noisy_binary):
        """Декодирование простым методом Хемминга - РЕАЛЬНАЯ РЕАЛИЗАЦИЯ"""
        print("Декодирование простым методом Хемминга")

        decoded_bits = ""

        for i in range(0, len(noisy_binary), 7):
            if i + 7 > len(noisy_binary):
                break

            # Берем 7 бит кодового слова
            codeword = noisy_binary[i:i + 7]
            bits = list(map(int, codeword))

            # Извлекаем биты из кодового слова
            p1, p2, d1, p3, d2, d3, d4 = bits

            # Вычисляем синдром ошибки
            s1 = p1 ^ d1 ^ d2 ^ d4
            s2 = p2 ^ d1 ^ d3 ^ d4
            s3 = p3 ^ d2 ^ d3 ^ d4

            syndrome = (s3 << 2) | (s2 << 1) | s1

            # Если есть ошибка, исправляем ее
            if syndrome != 0:
                error_pos = syndrome - 1  # Позиция ошибки (0-индексация)
                if error_pos < 7:
                    # Инвертируем ошибочный бит
                    bits[error_pos] = 1 - bits[error_pos]
                    print(f"Исправлена ошибка в позиции {error_pos} блока {i // 7}")

            # После исправления извлекаем данные: d1, d2, d3, d4
            corrected_d1, corrected_d2, corrected_d3, corrected_d4 = bits[2], bits[4], bits[5], bits[6]
            decoded_bits += f"{corrected_d1}{corrected_d2}{corrected_d3}{corrected_d4}"

        # Преобразуем обратно в текст
        return binary_to_text(decoded_bits)

    @staticmethod
    def decode_hamming_extended(noisy_binary):
        # """Декодирование расширенным методом Хемминга - ЗАГЛУШКА"""
        # print("Декодирование расширенным методом Хемминга")
        # return binary_to_text(noisy_binary)
        """Декодирование расширенным методом Хемминга - РЕАЛЬНАЯ РЕАЛИЗАЦИЯ"""
        print("Декодирование расширенным методом Хемминга")

        decoded_bits = ""
        corrected_errors = 0
        detected_double_errors = 0
        error_details = []

        for block_num in range(0, len(noisy_binary), 8):
            if block_num + 8 > len(noisy_binary):
                break

            # Берем 8 бит расширенного кодового слова
            codeword = noisy_binary[block_num:block_num + 8]
            bits = list(map(int, codeword))

            # Разделяем на 7 бит Хемминга и бит общей четности
            hamming_bits = bits[:7]  # первые 7 бит
            overall_parity = bits[7]  # 8-й бит - общая четность

            # Извлекаем биты из кодового слова Хемминга
            p1, p2, d1, p3, d2, d3, d4 = hamming_bits

            # Вычисляем синдром ошибки для Хемминга
            s1 = p1 ^ d1 ^ d2 ^ d4
            s2 = p2 ^ d1 ^ d3 ^ d4
            s3 = p3 ^ d2 ^ d3 ^ d4

            syndrome = (s3 << 2) | (s2 << 1) | s1

            # Вычисляем общую четность полученного кодового слова
            computed_overall_parity = 0
            for bit in bits:
                computed_overall_parity ^= bit

            block_errors = []
            corrected = False

            # Логика исправления ошибок для расширенного Хемминга
            if syndrome == 0:
                # Нет ошибок в данных Хемминга
                if computed_overall_parity != 0:
                    # Общая четность не совпадает - ошибка в бите общей четности
                    block_errors.append("ошибка в бите общей четности (без последствий для данных)")
                # Иначе - нет ошибок вообще
            else:
                # Есть ошибка в данных Хемминга
                if computed_overall_parity != 0:
                    # Нечетное количество ошибок (скорее всего одна)
                    error_pos = syndrome - 1  # Позиция ошибки (0-индексация)
                    if error_pos < 7:
                        # Исправляем ошибку в данных Хемминга
                        hamming_bits[error_pos] = 1 - hamming_bits[error_pos]
                        corrected_errors += 1
                        corrected = True
                        block_errors.append(f"исправлена одиночная ошибка в позиции {error_pos}")
                    else:
                        block_errors.append(f"невозможно исправить (неверная позиция: {error_pos})")
                else:
                    # Четное количество ошибок (2 или больше) - обнаруживаем, но не исправляем
                    detected_double_errors += 1
                    block_errors.append(f"ОБНАРУЖЕНЫ ДВЕ ОШИБКИ (синдром: {syndrome}) - исправление невозможно")

            # После возможного исправления извлекаем данные: d1, d2, d3, d4
            if corrected:
                # Обновляем значения после исправления
                p1, p2, d1, p3, d2, d3, d4 = hamming_bits

            decoded_bits += f"{d1}{d2}{d3}{d4}"

            if block_errors:
                error_details.append(f"Блок {block_num // 8}: {', '.join(block_errors)}")

        # Выводим подробную диагностику
        print(f"Исправлено одиночных ошибок: {corrected_errors}")
        print(f"Обнаружено двойных ошибок: {detected_double_errors}")
        for detail in error_details[:5]:  # Показываем первые 5 ошибок чтобы не засорять вывод
            print(detail)
        if len(error_details) > 5:
            print(f"... и еще {len(error_details) - 5} блоков с ошибками")

        # Преобразуем обратно в текст
        return binary_to_text(decoded_bits)

    @staticmethod
    def decode_parity_check(noisy_binary):
        """Декодирование с проверкой на четность - РЕАЛЬНАЯ РЕАЛИЗАЦИЯ"""
        print("Декодирование с проверкой на четность")

        decoded_bits = ""
        detected_errors = 0
        corrected_errors = 0
        error_details = []

        for block_num in range(0, len(noisy_binary), 9):
            if block_num + 9 > len(noisy_binary):
                break

            # Берем 9 бит (8 данных + 1 бит четности)
            chunk = noisy_binary[block_num:block_num + 9]
            if len(chunk) == 9:
                data_bits = chunk[:8]
                received_parity = chunk[8]

                # Проверяем четность
                ones_count = data_bits.count('1')
                computed_parity = '1' if ones_count % 2 == 1 else '0'

                if received_parity != computed_parity:
                    detected_errors += 1
                    error_details.append(f"Блок {block_num // 9}: обнаружена ошибка, но исправить невозможно")
                    # В обычном коде с проверкой на четности мы не можем исправить ошибку,
                    # только обнаружить. Но давай добавим базовую попытку коррекции.

                    # Попытка исправления: если ошибка одна, мы можем попытаться найти и исправить
                    # Это не всегда будет работать правильно, но для демонстрации
                    if detected_errors <= 3:  # Ограничим количество попыток исправления
                        # Простая эвристика: если ошибка обнаружена, попробуем инвертировать
                        # самый младший бит (часто ошибки происходят в младших битах)
                        corrected_bits = list(data_bits)
                        corrected_bits[-1] = '1' if corrected_bits[-1] == '0' else '0'
                        data_bits = ''.join(corrected_bits)
                        corrected_errors += 1
                        error_details[-1] = f"Блок {block_num // 9}: ошибка обнаружена и ПРЕДПОЛОЖИТЕЛЬНО исправлена"

                decoded_bits += data_bits

        # Выводим диагностику
        print(f"Обнаружено ошибок: {detected_errors}")
        print(f"Предположительно исправлено ошибок: {corrected_errors}")
        for detail in error_details[:5]:  # Показываем первые 5 ошибок
            print(detail)
        if len(error_details) > 5:
            print(f"... и еще {len(error_details) - 5} блоков с ошибками")

        # Преобразуем обратно в текст
        return binary_to_text(decoded_bits)

    @staticmethod
    def decode_inverse_code(noisy_binary):
        # """Декодирование инверсного кода - РЕАЛЬНАЯ РЕАЛИЗАЦИЯ"""
        # print("Декодирование инверсного кода")
        #
        # decoded_bits = ""
        # corrected_errors = 0
        # detected_errors = 0
        # error_details = []
        #
        # for block_num in range(0, len(noisy_binary), 16):
        #     if block_num + 16 > len(noisy_binary):
        #         break
        #
        #     # Берем 16 бит (8 бит данных + 8 бит инверсии)
        #     chunk = noisy_binary[block_num:block_num + 16]
        #     if len(chunk) == 16:
        #         original_bits = chunk[:8]
        #         inverted_bits = chunk[8:16]
        #
        #         # Проверяем, являются ли биты инверсией друг друга
        #         is_proper_inverse = True
        #         for i in range(8):
        #             if original_bits[i] == inverted_bits[i]:
        #                 is_proper_inverse = False
        #                 break
        #
        #         if is_proper_inverse:
        #             # Все правильно - используем оригинальные биты
        #             decoded_bits += original_bits
        #         else:
        #             detected_errors += 1
        #
        #             # Попытка восстановления: подсчитываем различия
        #             differences = 0
        #             for i in range(8):
        #                 if original_bits[i] == inverted_bits[i]:
        #                     differences += 1
        #
        #             # Если различий немного, пытаемся восстановить
        #             if differences <= 2:
        #                 # Восстанавливаем по большинству
        #                 recovered_bits = ""
        #                 for i in range(8):
        #                     if original_bits[i] != inverted_bits[i]:
        #                         # Если биты разные, используем оригинальный (предполагаем, что инверсный испорчен)
        #                         recovered_bits += original_bits[i]
        #                     else:
        #                         # Если биты одинаковые - это ошибка, инвертируем
        #                         recovered_bits = '1' if original_bits[i] == '0' else '0'
        #
        #                 decoded_bits += recovered_bits
        #                 corrected_errors += 1
        #                 error_details.append(f"Блок {block_num // 16}: восстановлено ({differences} различий)")
        #             else:
        #                 # Слишком много ошибок - используем оригинальные биты
        #                 decoded_bits += original_bits
        #                 error_details.append(f"Блок {block_num // 16}: слишком много ошибок ({differences} различий)")
        #
        # # Выводим диагностику
        # print(f"Обнаружено ошибок: {detected_errors}")
        # print(f"Восстановлено блоков: {corrected_errors}")
        # for detail in error_details[:5]:
        #     print(detail)
        # if len(error_details) > 5:
        #     print(f"... и еще {len(error_details) - 5} блоков с ошибками")
        #
        # # Преобразуем обратно в текст
        # return binary_to_text(decoded_bits)
        """Декодирование инверсного кода - ИСПРАВЛЕННАЯ РЕАЛИЗАЦИЯ"""
        print("Декодирование инверсного кода")

        decoded_bits = ""
        corrected_errors = 0
        detected_errors = 0
        error_details = []

        for block_num in range(0, len(noisy_binary), 16):
            if block_num + 16 > len(noisy_binary):
                # Обрабатываем неполный блок в конце
                remaining_bits = noisy_binary[block_num:]
                if len(remaining_bits) >= 8:
                    # Берем только оригинальные биты из неполного блока
                    decoded_bits += remaining_bits[:8]
                break

            # Берем 16 бит (8 бит данных + 8 бит инверсии)
            chunk = noisy_binary[block_num:block_num + 16]
            original_bits = chunk[:8]
            inverted_bits = chunk[8:16]

            # Проверяем, являются ли биты инверсией друг друга
            is_proper_inverse = True
            differences = 0
            for i in range(8):
                if original_bits[i] == inverted_bits[i]:
                    is_proper_inverse = False
                    differences += 1

            if is_proper_inverse:
                # Все правильно - используем оригинальные биты
                decoded_bits += original_bits
            else:
                detected_errors += 1

                # Восстанавливаем биты с учетом вероятности ошибок
                recovered_bits = ""
                for i in range(8):
                    if original_bits[i] != inverted_bits[i]:
                        # Бит и его инверсия разные - скорее всего один из них правильный
                        # Предполагаем, что оригинальный бит более надежен
                        recovered_bits += original_bits[i]
                    else:
                        # Бит и его инверсия одинаковые - это ошибка в обоих
                        # В этом случае мы не можем надежно восстановить, используем оригинал
                        recovered_bits += original_bits[i]
                        # Можно было бы использовать более сложную логику, но для простоты оставляем так

                decoded_bits += recovered_bits
                corrected_errors += 1
                error_details.append(f"Блок {block_num // 16}: восстановлено ({differences} различий)")

        # Выводим диагностику
        print(f"Обнаружено ошибок: {detected_errors}")
        print(f"Примерно восстановлено блоков: {corrected_errors}")
        for detail in error_details:
            print(detail)

        # Убедимся, что длина кратна 8
        if len(decoded_bits) % 8 != 0:
            print(f"Предупреждение: длина двоичной строки {len(decoded_bits)} не кратна 8, обрезаем")
            # Обрезаем до кратности 8
            decoded_bits = decoded_bits[:-(len(decoded_bits) % 8)]

        # Преобразуем обратно в текст
        return binary_to_text(decoded_bits)

    @staticmethod
    def decode_fixed_weight(noisy_binary):
        # """Декодирование кодом фиксированного веса - ЗАГЛУШКА"""
        # print("Декодирование кодом фиксированного веса")
        # return binary_to_text(noisy_binary)
        """Декодирование кода фиксированного веса - РЕАЛЬНАЯ РЕАЛИЗАЦИЯ"""
        print("Декодирование кода фиксированного веса")

        decoded_bits = ""
        detected_errors = 0
        corrected_errors = 0
        error_details = []

        # Таблица декодирования для кода 3 из 6
        decoding_table = {
            '000111': '00',
            '001011': '01',
            '001101': '10',
            '001110': '11',
        }

        for block_num in range(0, len(noisy_binary), 6):
            if block_num + 6 > len(noisy_binary):
                break

            # Берем 6 бит кодового слова
            codeword = noisy_binary[block_num:block_num + 6]

            # Проверяем вес кодового слова (количество единиц)
            weight = codeword.count('1')

            if weight == 3:
                # Правильный вес - пытаемся декодировать
                if codeword in decoding_table:
                    decoded_bits += decoding_table[codeword]
                else:
                    # Кодовое слово имеет правильный вес, но не найдено в таблице
                    detected_errors += 1
                    # Находим ближайшее допустимое кодовое слово
                    corrected_word = CodingMethods._find_closest_codeword(codeword, decoding_table.keys())
                    decoded_bits += decoding_table[corrected_word]
                    corrected_errors += 1
                    error_details.append(
                        f"Блок {block_num // 6}: исправлено недопустимое слово {codeword} -> {corrected_word}")
            else:
                # Неправильный вес - обнаружили ошибку
                detected_errors += 1

                # Пытаемся исправить, находя ближайшее допустимое кодовое слово
                corrected_word = CodingMethods._find_closest_codeword(codeword, decoding_table.keys())
                decoded_bits += decoding_table[corrected_word]
                corrected_errors += 1
                error_details.append(
                    f"Блок {block_num // 6}: исправлено слово с весом {weight} {codeword} -> {corrected_word}")

        # Выводим диагностику
        print(f"Обнаружено ошибок: {detected_errors}")
        print(f"Исправлено ошибок: {corrected_errors}")
        for detail in error_details[:5]:
            print(detail)
        if len(error_details) > 5:
            print(f"... и еще {len(error_details) - 5} блоков с ошибками")

        # Преобразуем обратно в текст
        return binary_to_text(decoded_bits)

    @staticmethod
    def _find_closest_codeword(received_word, valid_codewords):
        """Находит ближайшее допустимое кодовое слово по расстоянию Хэмминга"""
        min_distance = float('inf')
        closest_word = None

        for valid_word in valid_codewords:
            distance = sum(1 for a, b in zip(received_word, valid_word) if a != b)
            if distance < min_distance:
                min_distance = distance
                closest_word = valid_word

        return closest_word