#!/usr/bin/env python3
"""
Brief description of what this script does.
"""

import sys


def main():
    """Main entry point of the script."""
    print("Hello, world!")
    
users = {
    "ivan": {
        "password": "1234",
        "grades": [12, 10, 8, 4, 11, 3, 9]
    },
    "petro": {
        "password": "5678",
        "grades": [5, 7, 2, 10, 12, 4]
    },
    "olena": {
        "password": "1111",
        "grades": [11, 12, 9, 8, 10, 12]
    },
    "andriy": {
        "password": "2222",
        "grades": [3, 4, 5, 7, 2, 9]
    }
}

login = input("Введіть логін: ")
password = input("Введіть пароль: ")

if login in users and users[login]["password"] == password:

    grades = users[login]["grades"]

    print("\nВхід успішний!")
    print("Ваші оцінки:", grades)

    satisfactory = 0
    unsatisfactory = 0

    for grade in grades:
        if grade >= 5 and grade <= 12:
            satisfactory += 1
        elif grade >= 1 and grade <= 4:
            unsatisfactory += 1

    print("\nКількість задовільних оцінок:", satisfactory)
    print("Кількість незадовільних оцінок:", unsatisfactory)

else:
    print("\nПомилка! Неправильний логін або пароль.")
 


if __name__ == "__main__":
    main()