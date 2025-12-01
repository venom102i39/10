def powers_of_three(max_power):
    for i in range(max_power + 1):
        yield 3 ** i
for num in powers_of_three(7):
    print(num)
"""Завдання 3"""