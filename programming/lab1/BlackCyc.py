def ideal_gas(p=None, v=None, n=None, t=None, r=8.314):
    """Вычисляет одну из величин уравнения Менделеева-Клапейрона p*v = n*r*t."""
    if p is None:
        return n * r * t / v
    if v is None:
        return n * r * t / p
    if n is None:
        return p * v / (r * t)
    if t is None:
        return p * v / (n * r)
    return None


def remove_stop_words(text, **kwargs):
    """Удаляет из текста слова, перечисленные в параметре stop_words."""
    stop_words = kwargs.get("stop_words", [])
    words = text.split()
    filtered_words = []
    for word in words:
        if word not in stop_words:
            filtered_words.append(word)
    return " ".join(filtered_words)


def long_words(text):
    """Возвращает список слов, длина которых больше 4 символов."""
    return [word for word in text.split() if len(word) > 4]


print(ideal_gas(p=100000, v=0.025, n=1, t=None))
print(remove_stop_words("это простой текст для проверки", stop_words=["это", "для"]))
print(long_words("это простой текст для проверки"))
# Примеры вызова функций
