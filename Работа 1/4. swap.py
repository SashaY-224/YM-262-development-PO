first_room = input("Первая аудитория: ")
second_room = input("Вторая аудитория: ")

print("до обмена:")
print(first_room)
print(second_room)

temp = first_room
first_room = second_room
second_room = temp

print("После обмена")
print("first_room  =", first_room)
print("second_room =", second_room)
