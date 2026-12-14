# Задание 5. Разбор журнала событий
from events import events

level_count = {}
module_count = {}
error_times = []
users = set()

for line in events:
    parts = line.split()
    date = parts[0]
    time = parts[1]
    level = parts[2]
    module = parts[3]

    # Подсчёт по уровню
    if level in level_count:
        level_count[level] += 1
    else:
        level_count[level] = 1

    # Подсчёт по модулю
    if module in module_count:
        module_count[module] += 1
    else:
        module_count[module] = 1

    # Время ошибок
    if level == "ERROR":
        error_times.append(date + " " + time)

    # Пользователи
    if "Пользователь" in parts:
        idx = parts.index("Пользователь")
        if idx + 1 < len(parts):
            user = parts[idx + 1].strip(":")
            users.add(user)

print("Записи по уровню:")
for level, count in level_count.items():
    print(level, "-", count)

print("\nЗаписи по модулю:")
for module, count in module_count.items():
    print(module, "-", count)

print("\nВремя ошибок:")
for t in error_times:
    print(t)

print("\nПользователи:", sorted(users))