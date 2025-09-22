import numpy as np

a_input = input("Введіть числа для першого масиву через пробіл: ")
b_input = input("Введіть числа для другого масиву через пробіл: ")

a = np.array([float(x) for x in a_input.split()])
b = np.array([float(x) for x in b_input.split()])

if len(a) != len(b):
    print("Масиви повинні мати однакову довжину для операцій!")
else:
    print("\nДодавання:", a + b)
    print("Множення:", a * b)