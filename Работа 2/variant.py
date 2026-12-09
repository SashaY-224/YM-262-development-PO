books = int(input("Количество книг: "))
per_box = int(input("Книг в коробке: "))

full_boxes = books // per_box
remainder = books % per_box
total_boxes = (books + per_box - 1) // per_box

print(f"Полных коробок: {full_boxes}")
print(f"Остаток книг: {remainder}")
print(f"Всего коробок: {total_boxes}")