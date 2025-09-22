import numpy as np
import matplotlib.pyplot as plt

start = float(input("Введіть початок проміжку: "))
end = float(input("Введіть кінець проміжку: "))
step = float(input("Введіть крок: "))
x = np.arange(start, end + step, step)

y1 = x ** 2
y2 = x ** 3

plt.plot(x, y1, label="y = x^2", color='blue')
plt.plot(x, y2, label="y = x^3", color='red')
plt.xlabel("x-вісь")
plt.ylabel("y-вісь")
plt.title("Графік декількох функцій")
plt.legend()
plt.grid(True)
plt.show()