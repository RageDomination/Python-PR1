import numpy as np

arr1_input = input("Введіть числа для одномірного масиву через пробіл: ")
arr1 = np.array([float(x) for x in arr1_input.split()])
print("Одномірний масив:", arr1)
print("Розмірність:", arr1.shape)

rows = int(input("\nВведіть кількість рядків для двомірного масиву: "))
cols = int(input("Введіть кількість стовпців для двомірного масиву: "))
arr2 = []

print("Введіть елементи рядків через пробіл:")
for i in range(rows):
    row = [float(x) for x in input(f"Рядок {i+1}: ").split()]
    arr2.append(row)

arr2 = np.array(arr2)
print("\nДвомірний масив:\n", arr2)
print("Розмірність:", arr2.shape)