try:
    first_number, second_number = int(input("Введите первое число: ")), int(input("Введите первое число: "))
    result = first_number / second_number
except ValueError:
    print("\nОшибка! Введите числовые значения!\n")
except ZeroDivisionError:
    print("\nОшибка! Попытка деления на 0\n")
else:
    print("\nРезультат деления: ", result, "\n")
finally:
    print("Работа программы завершена!")