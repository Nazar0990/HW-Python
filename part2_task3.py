def square(number):
    return number ** 2


def cube(number):
    return number ** 3


def calculate(list_to_work, function_to_call):
    result = []

    for number in list_to_work:
        result.append(function_to_call(number))

    return result


numbers = [2, 3, 4, 5]

choice = input("Оберіть дію (1 - квадрат, 2 - куб): ")

if choice == "1":
    result = calculate(numbers, square)
    print("Квадрати чисел:", result)
elif choice == "2":
    result = calculate(numbers, cube)
    print("Куби чисел:", result)
else:
    print("Неправильний вибір!")