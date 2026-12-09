price = int(input("Цена одной тетради (руб.): "))
count = int(input("Количество тетрадей: "))
paid = int(input("Передано (руб.): "))

cost = price * count
change = paid - cost

print(f"Стоимость: {cost}")
print(f"Сдача: {change}")