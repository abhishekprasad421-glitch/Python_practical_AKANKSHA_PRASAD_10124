# AKANKSHA PRASAD
# RU-25-10124
# UNIT-1


text = input("Enter a paragraph: ")
password = input("Enter password: ")

# String analysis
print("\nUPPERCASE:", text.upper())
print("LOWERCASE:", text.lower())
print("WORD COUNT:", len(text.split()))
print("CHARACTER COUNT:", len(text))

# Palindrome words
words = text.split()
print("\nPalindrome Words:")

for word in words:
    clean = word.lower().strip(".,!?")
    if len(clean) > 1 and clean == clean[::-1]:
        print(clean)

# Reversed words
print("\nReversed Words:")
for word in words:
    print(word[::-1], end=" ")

# Password analysis
length = len(password)
upper = any(ch.isupper() for ch in password)
lower = any(ch.islower() for ch in password)
digit = any(ch.isdigit() for ch in password)
special = any(not ch.isalnum() for ch in password)
space = any(ch.isspace() for ch in password)

score = 0

if length >= 8:
    score += 1
if upper:
    score += 1
if lower:
    score += 1
if digit:
    score += 1
if special and not space:
    score += 1

print("\nPassword Strength:", score, "/5")

if score == 5:
    print("Strong Password")
elif score >= 3:
    print("Medium Password")
else:
    print("Weak Password")

# Masked preview
if len(password) <= 4:
    print("Masked Password:", "*" * len(password))
else:
    print("Masked Password:",
          password[:2] + "*" * (len(password)-4) + password[-2:])



# PS C:\Users\VICTUS\Desktop\AKANKSHA PYTHON!!>

#OUTPUT------
# Enter a paragraph: Madam is a good student
# Enter password: hello@1234

# UPPERCASE: MADAM IS A GOOD STUDENT
# LOWERCASE: madam is a good student
# WORD COUNT: 5
# CHARACTER COUNT: 23

# Palindrome Words:
# madam

# Reversed Words:
# madaM si a doog tneduts 
# Password Strength: 4 /5
# Medium Password
# Masked Password: he******34