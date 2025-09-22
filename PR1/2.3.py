import numpy as np

step = float(input("Введіть крок для масиву від 0 до 1: "))
arr_range = np.arange(0, 1 + step, step)
print("Масив:\n", arr_range)