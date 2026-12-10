n = int(input("Введите целое число от 0 до 100: "))

if n < 0 or n > 100:
    print("Ошибка диапазона")
elif n <= 49:
    print("Свободно")
elif n <= 89:
    print("Мало места")
else:
    print("Почти заполнено")