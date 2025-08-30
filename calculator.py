#calculator

print("Select operations for calculations:\n"
      "1.Addition \n"
      "2.Subtraction \n"
      "3.Multiplication\n"
      "4.Division\n"
      "5.Exponents\n")
a = int(input("Enter 1st number: "))
b = int(input("Enter 2nd number: "))
op = input("Enter operations(1-5): ")

if op == "1":
    print("Addition = ", a+b)
elif op == "2":
    print("Subtraction = ", a-b)
elif op == "3":
    print("Multiplication = ", a*b)
elif op == "4":
    print("Division = ", a/b)
elif op == "5":
    print("Exponents = ", a**b)
else:
    print("Invalid choice")