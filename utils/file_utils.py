import os

def read_file(filepath):
    """
    Чтение текста из файла
    """
    try:
        with open(filepath, 'r', encoding='utf-8') as file:
            return file.read()
    except UnicodeDecodeError:
        # Пробуем другие кодировки если UTF-8 не работает
        try:
            with open(filepath, 'r', encoding='cp1251') as file:
                return file.read()
        except:
            return ""
    except Exception as e:
        print(f"Ошибка чтения файла: {e}")
        return ""


def write_file(filepath, content):
    """
    Запись текста в файл
    """
    try:
        with open(filepath, 'w', encoding='utf-8') as file:
            file.write(content)
        return True
    except Exception as e:
        print(f"Ошибка записи файла: {e}")
        return False


def get_sample_texts():
    """
    Получение примеров текстов из папки data/sample_texts
    """
    sample_texts = []
    sample_dir = "data/sample_texts"

    #
    if os.path.exists(sample_dir):
        for filename in os.listdir(sample_dir):
            if filename.endswith('.txt'):
                filepath = os.path.join(sample_dir, filename)
                content = read_file(filepath)
                if content:
                    sample_texts.append({
                        'name': filename,
                        'content': content,
                        'filepath': filepath  # Добавляем полный путь
                    })

    return sample_texts