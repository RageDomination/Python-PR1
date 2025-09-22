import numpy as np

x_input = input("Введіть числа для першого масиву для скалярного добутку через пробіл: ")
y_input = input("Введіть числа для другого масиву: ")

x = np.array([float(i) for i in x_input.split()])
y = np.array([float(i) for i in y_input.split()])

if len(x) != len(y):
    print("Масиви повинні бути однакової довжини для скалярного добутку!")
else:
    dot_product = np.dot(x, y)
    print("Скалярний добуток:", dot_product)