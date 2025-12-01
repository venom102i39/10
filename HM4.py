import random
import string
def random_letters(count):
    for _ in range(count):
        yield random.choice(string.ascii_lowercase)
number = int(input("Скільки випадкових букв згенерувати? "))
for letter in random_letters(number):
    print(letter)
"""Завдання 4"""