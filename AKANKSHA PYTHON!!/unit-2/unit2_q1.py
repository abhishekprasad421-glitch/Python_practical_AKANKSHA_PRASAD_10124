# AKANKSHA PRASAD
# RU-25-10124
# UNIT-2

def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)


def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n-1)


def recursive_sum(lst):
    if len(lst) == 0:
        return 0
    return lst[0] + recursive_sum(lst[1:])


def search(lst, target):
    if not lst:
        return False
    if lst[0] == target:
        return True
    return search(lst[1:], target)


def display(name="Student", course="Python"):
    print("Name:", name)
    print("Course:", course)


def calculate(*numbers):
    return sum(numbers)


def student_details(**details):
    for key, value in details.items():
        print(key, ":", value)


def pipeline():
    n = int(input("Enter number: "))

    print("Fibonacci:", fibonacci(n))
    print("Factorial:", factorial(n))

    size = int(input("Enter list size: "))
    numbers = []

    for i in range(size):
        numbers.append(int(input("Enter number: ")))

    print("Original List:", numbers)

    positive = list(filter(lambda x: x >= 0, numbers))
    print("Non-negative Numbers:", positive)

    even = list(filter(lambda x: x % 2 == 0, positive))
    print("Even Numbers:", even)

    squared = list(map(lambda x: x ** 2, even))
    print("Squared Values:", squared)

    print("Recursive Sum:", recursive_sum(numbers))

    target = int(input("Enter search element: "))
    print("Element Found:", search(numbers, target))

    display()
    display("Akanksha", "Python")

    print("Total:", calculate(10, 20, 30))

    student_details(name="Akanksha", roll=101, course="Python")


pipeline()

# PS C:\Users\VICTUS\Desktop\AKANKSHA PYTHON!!
# Enter number: 5
# Fibonacci: 5
# Factorial: 120
# Enter list size: 4
# Enter number: 2
# Enter number: -3
# Enter number: 4
# Enter number: 6
# Original List: [2, -3, 4, 6]
# Non-negative Numbers: [2, 4, 6]
# Even Numbers: [2, 4, 6]
# Squared Values: [4, 16, 36]
# Enter search element: 4
# Element Found: True
# Name: Student
# Course: Python
# Name: Akanksha
# Course: Python
# Total: 60
# name : Akanksha
# roll : 101
# course : Python