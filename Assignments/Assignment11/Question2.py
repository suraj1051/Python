num = int(input("Enter a number: "))
num = abs(num)
digit = 1
while num >= 10:
    num = num // 10
    digit = digit + 1

print("Number of digits in the given number is : ", digit)