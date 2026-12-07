#first = "2"
#second = "3"
#print(first + second)

#Причина ошибки: first и second — строки, поэтому + работал как сложение строк, а не сложение.
first = "2"
second = "3"
print("Сумма чисел:", int(first) + int(second))
