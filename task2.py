def numbers_outside_range(numbers, start, end):
    for number in numbers:
        if number < start or number > end:
            yield number


numbers = [5, 10, 15, 20, 25, 30, 35, 40]

start = int(input("Введіть початок діапазону: "))
end = int(input("Введіть кінець діапазону: "))

print("Числа поза діапазоном:")

for number in numbers_outside_range(numbers, start, end):
    print(number, end=" ")