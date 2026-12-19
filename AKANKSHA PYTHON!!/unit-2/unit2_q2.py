# AKANKSHA PRASAD
# RU-25-10124
# UNIT-2

import math

history = []

class NegativeSqrtError(Exception):
    pass


def calculator():
    while True:
        print("\n===== SCIENTIFIC CALCULATOR =====")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Power")
        print("6. Square Root")
        print("7. Logarithm")
        print("8. Sine")
        print("9. Cosine")
        print("10. Show History")
        print("11. Exit")

        try:
            choice = int(input("Enter your choice: "))

            if choice == 11:
                print("Calculator Closed")
                break

            if choice == 10:
                print("\nCalculation History:")
                for item in history:
                    print(item)
                continue

            if choice < 1 or choice > 9:
                print("Invalid Choice")
                continue

            if choice in [1, 2, 3, 4, 5]:
                a = float(input("Enter first number: "))
                b = float(input("Enter second number: "))

                if choice == 1:
                    result = a + b
                    operation = "Addition"

                elif choice == 2:
                    result = a - b
                    operation = "Subtraction"

                elif choice == 3:
                    result = a * b
                    operation = "Multiplication"

                elif choice == 4:
                    result = a / b
                    operation = "Division"

                elif choice == 5:
                    result = math.pow(a, b)
                    operation = "Power"

            else:
                a = float(input("Enter number: "))

                if choice == 6:
                    if a < 0:
                        raise NegativeSqrtError(
                            "Square root of negative number not allowed"
                        )
                    result = math.sqrt(a)
                    operation = "Square Root"

                elif choice == 7:
                    result = math.log(a)
                    operation = "Logarithm"

                elif choice == 8:
                    result = math.sin(math.radians(a))
                    operation = "Sine"

                elif choice == 9:
                    result = math.cos(math.radians(a))
                    operation = "Cosine"

            print("Result:", result)

            history.append({
                "Operation": operation,
                "Input": a,
                "Result": result
            })

        except ValueError:
            print("Error: Please enter valid numbers")

        except ZeroDivisionError:
            print("Error: Cannot divide by zero")

        except OverflowError:
            print("Error: Number is too large")

        except NegativeSqrtError as e:
            print("Custom Error:", e)

        except Exception as e:
            print("Error:", e)

        finally:
            print("Operation completed")


calculator()

# PS C:\Users\VICTUS\Desktop\AKANKSHA PYTHON!! 

# ===== SCIENTIFIC CALCULATOR =====
# 1. Addition
# 2. Subtraction
# 3. Multiplication
# 4. Division
# 5. Power
# 6. Square Root
# 7. Logarithm
# 8. Sine
# 9. Cosine
# 10. Show History
# 11. Exit
# Enter your choice:  1
# Enter first number: 20
# Enter second number: 10
# Result: 30.0
# Operation completed