name = input("Enter your name: ")
age = int(input("Enter your age: "))
print(f"Hello, {name}! You are {age} years old.\n")

a = float(input("Enter the first number: "))
b = float(input("Enter the second number: "))
print("Sum:", a + b)
print("Difference:", a - b)
print("Product:", a * b)
if b != 0:
    print("Division result:", a / b)
else:
    print("Cannot divide by zero.")
print()

name2 = input("Enter your name again: ")
age2 = int(input("Enter your age: "))
years_left = 100 - age2
print(f"{name2}, you will be 100 years old in {years_left} years.")
