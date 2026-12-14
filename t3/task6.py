# Задание 6. Вывод итогового отчёта в виде выровненной таблицы
from events import events

level_count = {}
module_count = {}

for line in events:
    parts = line.split()
    level = parts[2]
    module = parts[3]
    level_count[level] = level_count.get(level, 0) + 1
    module_count[module] = module_count.get(module, 0) + 1

print("=" * 40)
print(f"{'УРОВЕНЬ':<10} {'КОЛИЧЕСТВО':>10}")
print("-" * 40)
for level in sorted(level_count):
    print(f"{level:<10} {level_count[level]:>10}")
print("=" * 40)

print()
print("=" * 40)
print(f"{'МОДУЛЬ':<12} {'КОЛИЧЕСТВО':>10}")
print("-" * 40)
for module in sorted(module_count):
    print(f"{module:<12} {module_count[module]:>10}")
print("=" * 40)