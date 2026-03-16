print("Введите первое число", end = ": ")
first_number = input()

print("Введите второе число", end = ": ")
second_number = input()

print()
try:
    result = int(first_number) / int(second_number)
except ValueError:
    print("Ошибка! Введите числовые значения!", "\n")
except ZeroDivisionError:
    print("Ошибка! Попытка деления на 0", "\n")
else:
    print("Результат деления: ", result, "\n")
finally:
    print("Работа программы завершена!")