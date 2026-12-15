import time


def calculate_time(func):
    def wrapper(*args, **kwargs):
        start_time = time.time()

        result = func(*args, **kwargs)

        end_time = time.time()

        print("Час виконання:", end_time - start_time, "секунд")

        return result

    return wrapper


@calculate_time
def even_numbers():
    numbers = []

    for number in range(100001):
        if number % 2 == 0:
            numbers.append(number)

    return numbers


numbers = even_numbers()

print("Кількість парних чисел:", len(numbers))
print("Усі парні числа:")
print(numbers)