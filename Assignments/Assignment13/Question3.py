Num = int(input("Enter One Number: "))
Sum = 0
for i in range(1, Num // 2 + 1):
    if Num % i == 0:
        Sum = Sum + i

if Sum == Num:
    print(Num, "is a Perfect Number")
else:
    print(Num, "is not a Perfect Number")