first_number = input("Введите первое число:")
second_number = input("Введите первое число:")

try:
    result = int(first_number) / int(second_number)
except ValueError:
    print("\nОшибка! Введите числовые значения!\n")
except ZeroDivisionError:
    print("\nОшибка! Попытка деления на 0\n")
else:
    print("\nРезультат деления: ", result, "\n")
finally:
    print("Работа программы завершена!")