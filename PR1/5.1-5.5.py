import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import load_diabetes

print("Завантаження Diabetes Dataset...")
data = load_diabetes(as_frame=True)
df = data.frame

print("\n5.1. Середні значення атрибутів:")
print(df.mean())

print("\n5.2. Побудова гістограм...")
df.hist(figsize=(12, 10), bins=20)
plt.suptitle("Гістограми атрибутів", fontsize=16)
plt.show()

print("\n5.3. Побудова бокс-плотів...")
df.boxplot(figsize=(14, 8), rot=45)
plt.title("Бокс-плоти атрибутів")
plt.show()

df['target_group'] = np.where(df['target'] > df['target'].median(), "Високий", "Низький")

print("\n5.4. Порівняння розподілів між групами...")
df.boxplot(column='bmi', by='target_group')
plt.title("Бокс-плот BMI для різних груп цільової змінної")
plt.suptitle("")
plt.xlabel("Група")
plt.ylabel("BMI")
plt.show()

print("\n5.5. Кореляційна матриця атрибутів:")
corr_matrix = df.select_dtypes(include=[np.number]).corr()
print(corr_matrix)

plt.figure(figsize=(10, 8))
plt.imshow(corr_matrix, cmap="coolwarm", interpolation="none")
plt.colorbar(label="Кореляція")
plt.xticks(range(len(corr_matrix.columns)), corr_matrix.columns, rotation=90)
plt.yticks(range(len(corr_matrix.columns)), corr_matrix.columns)
plt.title("Кореляційна матриця")
plt.show()
