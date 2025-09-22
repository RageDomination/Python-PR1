import numpy as np
import matplotlib.pyplot as plt

size = int(input("Введіть кількість випадкових чисел для гістограми: "))

data = np.random.randn(size)

plt.hist(data, bins=10, color='green', edgecolor='black')
plt.xlabel("Значення")
plt.ylabel("Частота")
plt.title("Гістограма випадкових чисел")
plt.grid(True)
plt.show()