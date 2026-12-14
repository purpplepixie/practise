# Задание 3. Приведение номера телефона к формату +7XXXXXXXXXX
def normalize_phone(phone):
    digits = ""
    for ch in phone:
        if ch.isdigit():
            digits += ch

    if len(digits) == 11 and digits[0] == "8":
        digits = "7" + digits[1:]
    elif len(digits) == 10:
        digits = "7" + digits
    elif len(digits) == 11 and digits[0] == "7":
        pass
    else:
        return "Ошибка: неверный формат номера"

    return "+" + digits

# Проверка
phones = ["8 (701) 123-45-67", "+7 701 123 45 67", "87011234567", "7011234567", "12345"]
for p in phones:
    print(p, "->", normalize_phone(p))
    