def fibonacci_in_range(start, end):
    a = 0
    b = 1

    while a <= end:
        if a >= start:
            yield a

        a, b = b, a + b


start = int(input("Введіть початок діапазону: "))
end = int(input("Введіть кінець діапазону: "))

print("Числа Фібоначчі:")

for number in fibonacci_in_range(start, end):
    print(number, end=" ")