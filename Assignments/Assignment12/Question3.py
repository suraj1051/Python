Num = int(input("Enter One Number"))
Num1 = int(input("Enter One Number"))

Multiplication = lambda Num, Num1: Num * Num1
print("Multiplication of", Num, "and", Num1, "is:", Multiplication(Num, Num1))

Addition = lambda Num, Num1: Num + Num1
print("Addition of", Num, "and", Num1, "is:", Addition(Num, Num1))

Subtraction = lambda Num, Num1: Num - Num1
print("Subtraction of", Num, "and", Num1, "is:", Subtraction(Num, Num1))

Division = lambda Num, Num1: Num / Num1
print("Division of", Num, "and", Num1, "is:", Division(Num, Num1))