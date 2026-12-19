# AKANKSHA PRASAD
# RU-25-10124
#  unit-

while True:
    print("\n1. Prime Number")
    print("2. Armstrong Number")
    print("3. Palindrome Number")
    print("4. GCD and LCM")
    print("5. Numeric Pyramid")
    print("6. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        n = int(input("Enter number: "))
        if n < 2:
            print("Not Prime")
        else:
            prime = True
            for i in range(2, n):
                if n % i == 0:
                    prime = False
                    break

            if prime:
                print("Prime")
            else:
                print("Not Prime")

    elif choice == 2:
        n = int(input("Enter number: "))
        temp = n
        total = 0
        power = len(str(abs(n)))
        temp = abs(n)

        while temp > 0:
            digit = temp % 10
            total += digit ** power
            temp //= 10

        if n >= 0 and total == n:
            print("Armstrong Number")
        else:
            print("Not Armstrong Number")

    elif choice == 3:
        n = input("Enter number: ")
        if n == n[::-1]:
            print("Palindrome")
        else:
            print("Not Palindrome")

    elif choice == 4:
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))

        x, y = abs(a), abs(b)
        while y:
            x, y = y, x % y

        gcd = x
        lcm = abs(a * b) // gcd if gcd != 0 else 0

        print("GCD =", gcd)
        print("LCM =", lcm)

    elif choice == 5:
        rows = int(input("Enter rows: "))
        for i in range(1, rows + 1):
            for j in range(1, i + 1):
                print(j, end=" ")
            print()

    elif choice == 6:
        break

    else:
        print("Invalid Choice")


   #PS C:\Users\VICTUS\Desktop\AKANKSHA PYTHON!!
# OUTPUT-------
# 1. Prime Number
# 2. Armstrong Number
# 3. Palindrome Number
# 4. GCD and LCM
# 5. Numeric Pyramid
# 6. Exit
# Enter choice: 3
# Enter number: 121
# Palindrome
