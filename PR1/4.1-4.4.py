import pandas as pd
from sklearn.datasets import fetch_openml

print("Завантаження Boston Housing Dataset...")
boston = fetch_openml(name="boston", version=1, as_frame=True)
df = boston.frame

print("\nПерші 5 записів DataFrame:")
print(df.head())

print("\nСтатистична інформація (describe):")
print(df.describe())

print("\nКількість записів у кожному класі (MEDV):")
print(df['MEDV'].value_counts())
