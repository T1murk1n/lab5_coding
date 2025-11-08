def text_to_binary(text):
    """
    Преобразование текста в двоичную строку с использованием UTF-8
    """
    try:
        # Преобразуем текст в байты используя UTF-8
        byte_data = text.encode('utf-8')
        binary_string = ""

        # Каждый байт преобразуем в 8 бит
        for byte in byte_data:
            binary_string += format(byte, '08b')

        return binary_string
    except Exception as e:
        print(f"Ошибка преобразования текста в двоичный вид: {e}")
        return ""


def binary_to_text(binary_string):
    """
        Преобразование двоичной строки обратно в текст с использованием UTF-8
        с обработкой ошибок
        """
    try:
        # Проверяем, что длина двоичной строки кратна 8
        if len(binary_string) % 8 != 0:
            print(f"Предупреждение: длина двоичной строки {len(binary_string)} не кратна 8")
            # Обрезаем до кратности 8
            binary_string = binary_string[:-(len(binary_string) % 8)]

        # Преобразуем двоичную строку в байты
        byte_data = bytearray()
        for i in range(0, len(binary_string), 8):
            byte_str = binary_string[i:i + 8]
            if len(byte_str) == 8:
                byte_val = int(byte_str, 2)
                byte_data.append(byte_val)

        # Декодируем байты в текст используя UTF-8 с обработкой ошибок
        return byte_data.decode('utf-8', errors='replace')

    except Exception as e:
        print(f"Ошибка преобразования двоичного вида в текст: {e}")
        # Пытаемся восстановить хотя бы часть текста
        try:
            cleaned_bytes = bytearray()
            for byte in byte_data:
                if byte < 128:  # ASCII символы
                    cleaned_bytes.append(byte)
                else:
                    cleaned_bytes.append(63)  # '?' символ замены
            return cleaned_bytes.decode('utf-8', errors='replace')
        except:
            return "[Невозможно декодировать текст]"


def compare_encodings(text):
    """
    Сравнение разных методов кодирования
    """
    print(f"\nИсходный текст: '{text}'")

    # UTF-8 метод
    binary_utf8 = text_to_binary(text)
    decoded_utf8 = binary_to_text(binary_utf8)


    print(f"UTF-8 бит: {len(binary_utf8)}, восстановлено: '{decoded_utf8}'")
    print(f"Тексты совпадают: {text == decoded_utf8}")

def add_noise_to_binary(binary_string, p_1_to_0, p_0_to_1):
    """
    Добавление шума в двоичную строку
    """
    import random
    noisy_string = ""

    for bit in binary_string:
        if bit == '1':
            # С вероятностью p_1_to_0 заменяем 1 на 0
            if random.random() < p_1_to_0:
                noisy_string += '0'
            else:
                noisy_string += '1'
        else:  # bit == '0'
            # С вероятностью p_0_to_1 заменяем 0 на 1
            if random.random() < p_0_to_1:
                noisy_string += '1'
            else:
                noisy_string += '0'

    return noisy_string

def calculate_error_rate(original, noisy):
    """
    Расчет уровня ошибок между двумя двоичными строками
    """
    if len(original) != len(noisy):
        return 1.0  # 100% ошибка если длины не совпадают

    errors = 0
    for i in range(len(original)):
        if original[i] != noisy[i]:
            errors += 1

    return errors / len(original)

def calculate_success_rate(original_text, decoded_text):
    """
    Расчет процента успешного восстановления текста
    """
    if not original_text or not decoded_text:
        return 0.0

    correct_chars = 0
    min_len = min(len(original_text), len(decoded_text))

    for i in range(min_len):
        if original_text[i] == decoded_text[i]:
            correct_chars += 1

    return (correct_chars / len(original_text)) * 100

# new
def find_changed_bits(original_binary, noisy_binary):
    """
    Находит позиции измененных битов
    Возвращает список индексов где биты отличаются
    """
    changed_positions = []
    min_len = min(len(original_binary), len(noisy_binary))

    for i in range(min_len):
        if original_binary[i] != noisy_binary[i]:
            changed_positions.append(i)

    return changed_positions


def create_highlighted_binary(binary_text, changed_positions, block_size=7):
    """
    Создает HTML-текст с подсветкой измененных битов
    """
    if not changed_positions:
        # Если нет изменений, просто форматируем с пробелами
        formatted_text = ""
        for i in range(0, len(binary_text), block_size):
            if i + block_size <= len(binary_text):
                formatted_text += binary_text[i:i + block_size] + " "
        return formatted_text.strip()

    result = ""
    for i, bit in enumerate(binary_text):
        if i in changed_positions:
            # Подсвечиваем измененные биты красным
            result += f'<span style="background-color: #ffcccc; color: red; font-weight: bold;">{bit}</span>'
        else:
            result += bit

        # Добавляем пробелы для читаемости (каждые 8 бит)
        if (i + 1) % block_size == 0 and i + 1 < len(binary_text):
            result += " "

    return result



def format_binary_with_spaces(binary_text, block_size):
    """
    Форматирует двоичную строку с пробелами через каждые block_size бит
    """
    formatted = ""
    for i in range(0, len(binary_text), block_size):
        if i > 0:
            formatted += " "
        formatted += binary_text[i:i + block_size]
    return formatted


def format_binary_by_method(binary_text, method_name, changed_positions=None):
    """
    Форматирует двоичный текст в зависимости от метода кодирования
    """
    # Определяем размер блока в зависимости от метода
    block_sizes = {
        "hamming_simple": 7,
        "hamming_extended": 8,  # РАСШИРЕННЫЙ ХЕММИНГ - 8 бит
        "parity_check": 9,  # 8 данных + 1 бит четности
        "inverse_code": 16,  # 8 данных + 8 инверсии
        "fixed_weight": 6  # заглушка
    }

    block_size = block_sizes.get(method_name, 8)

    if changed_positions is None:
        # Простое форматирование без подсветки
        return format_binary_with_spaces(binary_text, block_size)
    else:
        # Форматирование с подсветкой
        return create_highlighted_binary(binary_text, changed_positions, block_size)