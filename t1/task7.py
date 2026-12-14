# Задание 7. Цикл while с накоплением: за сколько лет вклад удвоится

deposit = 500000     # начальный вклад
target = 1000000     # цель
rate = 0.08          # 8% годовых
years = 0

while deposit < target:
    deposit = deposit * (1 + rate)   # капитализация за год
    years = years + 1
    print("Год", years, ":", round(deposit, 2), "тенге")

print("Срок достижения цели:", years, "лет")