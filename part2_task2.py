def sum_lists(list1, list2):
    max_length = max(len(list1), len(list2))

    for i in range(max_length):
        a = list1[i] if i < len(list1) else 0
        b = list2[i] if i < len(list2) else 0

        yield a + b


list1 = [1, 3, 4, 2]
list2 = [8, 3, 5, 9]

print("Перший список:", list1)
print("Другий список:", list2)

result = list(sum_lists(list1, list2))

print("Результат:", result)