# Задание 3. Фильтрация заказов на сумму более 100 000 Т
from orders import orders

big_orders = [order for order in orders if order[3] > 100000]

print("Заказы свыше 100 000 Т:")
for order in big_orders:
    print("№", order[0], "-", order[3], "Т")

print("Номера заказов:", [order[0] for order in big_orders])