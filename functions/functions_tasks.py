# Техническое задание: Калькулятор на Python
# Цель: Разработать простой калькулятор на Python,
# который выполняет четыре основные арифметические операции.
#
# 1. Создать четыре отдельные функции
# add(a, b) — сложение двух чисел.
#
# subtract(a, b) — вычитание второго числа из первого.
#
# multiply(a, b) — умножение двух чисел.
#
# divide(a, b) — деление первого числа на второе.
#
# Каждая функция должна принимать два аргумента и возвращать результат.


def add(a, b):
    """сложение двух чисел"""
    return a + b


def subtract(a: float, b: float) -> float:
    """вычитание второго числа из первого"""
    return a - b


def multiply(a: float, b: float) -> float:
    """умножение двух чисел"""
    return a * b


def divide(a, b):
    """Делит первое число на второе. Вызывает ошибку при делении на ноль."""
    if b == 0:
        raise ValueError("На ноль делить нельзя!")
    return a / b



def divide(a: float, b: float) -> float:
    """Деление первого числа на второе"""
    try:
        return a / b
    except ZeroDivisionError:
        return "На ноль делить нельзя!"


print(add(1, 7))
print(subtract(15,10))
print(multiply(5,4))
print(divide(10, 0))


def calculate(a: float, b: float, operation: str) -> float:
    """Выполняет математическую операцию над двумя числами."""
    if operation == "+":
        return add(a, b)
    elif operation == "-":
        return subtract(a, b)
    elif operation == "*":
        return multiply(a, b)
    elif operation == "/":
        return divide(a, b)
    else:
        raise ValueError(f"Неизвестная операция: {operation}")




print(calculate(10,15,"*"))
