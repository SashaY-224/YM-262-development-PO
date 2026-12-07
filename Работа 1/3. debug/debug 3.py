#first = 4
#second = 7
#third = 10
#average = first + second + third / 3
#print(average)

# нарушен приоритет операций. Деление / выполняется раньше сложения,
# поэтому сначала вычисляется third / 3 = 10 / 3 ≈ 3.333,
#а затем 4 + 7 + 3.333 ≈ 14.333. Нужно сначала сложить все три числа,
# а потом разделить сумму на 3 — для этого сумма берётся в скобки.

first = 4
second = 7
third = 10
average = (first + second + third) / 3
print(average)

