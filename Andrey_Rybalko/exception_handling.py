try:
    result = int(input("Введите первое число:")) / int(input("Введите первое число:"))
except ValueError:
    print("\nОшибка! Введите числовые значения!\n")
except ZeroDivisionError:
    print("\nОшибка! Попытка деления на 0\n")
else:
    print("\nРезультат деления: ", result, "\n")
finally:
    print("Работа программы завершена!")