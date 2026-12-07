subject1 = input("Название первого предмета: ")
count1 = int(input(f"Количество занятий по предмету «{subject1}» за неделю: "))
while count1 < 0:
    count1 = int(input("Количество должно быть неотрицательным. Повторите: "))
duration1 = int(input(f"Продолжительность одного занятия по «{subject1}» (мин): "))
while duration1 <= 0:
    duration1 = int(input("Продолжительность должна быть положительной. Повторите: "))

subject2 = input("Название второго предмета: ")
count2 = int(input(f"Количество занятий по предмету «{subject2}» за неделю: "))
while count2 < 0:
    count2 = int(input("Количество должно быть неотрицательным. Повторите: "))
duration2 = int(input(f"Продолжительность одного занятия по «{subject2}» (мин): "))
while duration2 <= 0:
    duration2 = int(input("Продолжительность должна быть положительной. Повторите: "))

minutes1 = count1 * duration1
minutes2 = count2 * duration2
total_minutes = minutes1 + minutes2

# --- Доступное время (не меньше суммарной нагрузки) ---
min_hours = total_minutes / 60
available_hours = float(input(f"Доступное время на неделю в часах (не меньше {min_hours:.2f}): "))
while available_hours < min_hours:
    available_hours = float(input(
        f"Время не может быть меньше нагрузки ({min_hours:.2f} ч). Повторите: "
    ))

# --- Остаток и нагрузка за 4 недели ---
free_hours = available_hours - min_hours
four_weeks_hours = (total_minutes * 4) / 60

# --- Вывод ---
print()
print("=" * 46)
print("            НАГРУЗКА ЗА НЕДЕЛЮ")
print("=" * 46)
print(f"«{subject1}»: {minutes1} мин "
      f"({count1} зан. × {duration1} мин)")
print(f"«{subject2}»: {minutes2} мин "
      f"({count2} зан. × {duration2} мин)")
print("-" * 46)
print(f"Общая нагрузка:      {total_minutes} мин = {min_hours:.2f} ч")
print(f"Свободное время:     {free_hours:.2f} ч")
print(f"Нагрузка за 4 недели: {total_minutes * 4} мин = {four_weeks_hours:.2f} ч")
print("=" * 46)
