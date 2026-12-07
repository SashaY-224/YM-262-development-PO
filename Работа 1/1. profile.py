last_name = input("Фамилия: ")
first_name = input("Имя: ")
group = input("Группа: ")
city = input("Город: ")

age = int(input("Возраст (полных лет, 1–120): "))
while not (1 <= age <= 120):
    age = int(input("Возраст должен быть от 1 до 120. Повторите: "))

subject = input("Любимый предмет: ")

hours = float(input("Часов подготовки в неделю (неотрицательное число): "))
while hours < 0:
    hours = float(input("Часы не могут быть отрицательными. Повторите: "))

print()
print("=" * 40)
print("           КАРТОЧКА ПРОФИЛЯ")
print("=" * 40)
print(f"Фамилия:              {last_name}")
print(f"Имя:                  {first_name}")
print(f"Полное имя:           {first_name} {last_name}")
print(f"Группа:               {group}")
print(f"Город:                {city}")
print(f"Возраст:              {age}")
print(f"Возраст через 4 года: {age + 4}")
print(f"Любимый предмет:      {subject}")
print(f"Часов в неделю:       {hours:.2f}")
print(f"За 4 недели:          {hours * 4:.2f} ч")
print(f"В среднем в день:     {hours / 7:.2f} ч")
print("=" * 40)