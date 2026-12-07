# Вариант: заказ «Книжный магазин», позиции «Учебники» и «Сборники задач»

# --- Заголовок заказа и заказчик ---
order_name = input("Название заказа: ")
customer = input("Имя заказчика: ")

# --- Позиция 1: Учебники ---
item1_name = input("Название позиции 1: ")
item1_qty = int(input(f"Количество «{item1_name}»: "))
while item1_qty < 0:
    item1_qty = int(input("Количество должно быть неотрицательным. Повторите: "))
item1_price = float(input(f"Цена единицы «{item1_name}» (руб): "))
while item1_price < 0:
    item1_price = float(input("Цена не может быть отрицательной. Повторите: "))

# --- Позиция 2: Сборники задач ---
item2_name = input("Название позиции 2: ")
item2_qty = int(input(f"Количество «{item2_name}»: "))
while item2_qty < 0:
    item2_qty = int(input("Количество должно быть неотрицательным. Повторите: "))
item2_price = float(input(f"Цена единицы «{item2_name}» (руб): "))
while item2_price < 0:
    item2_price = float(input("Цена не может быть отрицательной. Повторите: "))

# --- Расчёт стоимостей позиций ---
item1_cost = item1_qty * item1_price
item2_cost = item2_qty * item2_price
goods_total = item1_cost + item2_cost

# --- Доставка ---
delivery = float(input("Стоимость доставки (руб): "))
while delivery < 0:
    delivery = float(input("Доставка не может быть отрицательной. Повторите: "))

total = goods_total + delivery

# --- Внесённая сумма (не меньше общей суммы) ---
paid = float(input(f"Внесённая сумма (не меньше {total:.2f}): "))
while paid < total:
    paid = float(input(f"Сумма не может быть меньше {total:.2f}. Повторите: "))

# --- Итоги ---
total_qty = item1_qty + item2_qty
change = paid - total

# --- Вывод ---
print()
print("=" * 50)
print(f"ЗАКАЗ: {order_name}")
print(f"Заказчик: {customer}")
print("=" * 50)
print(f"{item1_name} | {item1_qty} | {item1_price:.2f} | {item1_cost:.2f}")
print(f"{item2_name} | {item2_qty} | {item2_price:.2f} | {item2_cost:.2f}")
print("-" * 50)
print(f"Товары без доставки: {goods_total:.2f} руб.")
print(f"Доставка:            {delivery:.2f} руб.")
print(f"Итого с доставкой:   {total:.2f} руб.")
print(f"Всего единиц:        {total_qty}")
print(f"Внесено:             {paid:.2f} руб.")
print(f"Сдача:               {change:.2f} руб.")
print("=" * 50)