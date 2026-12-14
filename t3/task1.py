# Задание 1. Нормализация ФИО
def normalize_name(name):
    # strip() убирает пробелы по краям, split() делит на слова
    parts = name.strip().split()
    # каждое слово с заглавной буквы, соединяем одним пробелом
    return " ".join(part.capitalize() for part in parts)

# Проверка на примерах
test_names = ["  аСЕЛЬ   иВАНОВА  ", "данияр", "  ермек  кайратович  "]
for name in test_names:
    print("'" + name + "' -> '" + normalize_name(name) + "'")