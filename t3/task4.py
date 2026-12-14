# Задание 4. Проверка ИИН и извлечение даты рождения и пола
from datetime import datetime

def parse_iin(iin):
    if len(iin) != 12 or not iin.isdigit():
        return "Ошибка: ИИН должен состоять из 12 цифр"

    date_part = iin[:6]
    try:
        birth = datetime.strptime(date_part, "%d%m%y")
    except ValueError:
        return "Ошибка: неверная дата рождения"

    gender_digit = int(iin[6])
    if gender_digit % 2 == 1:
        gender = "Мужской"
    else:
        gender = "Женский"

    return birth.strftime("%d.%m.%Y"), gender

# Проверка
iins = ["010203400123", "950615300123", "123", "01020340012a", "320113400123"]
for iin in iins:
    print(iin, "->", parse_iin(iin))