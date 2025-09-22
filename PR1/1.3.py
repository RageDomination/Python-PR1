numbers = input("Введіть числа через пробіл: ").split()
numbers = [int(n) for n in numbers]

start = int(input("Введіть початок діапазону: "))
end = int(input("Введіть кінець діапазону: "))

for num in numbers:
    if start <= num <= end:
        print("Число в діапазоні:", num)
