Num = int(input("Enter One Number"))

factors = ()
for i in range(1,Num+1):
    if Num % i == 0:
        factors += (i,)

print("Factors of", Num, "are:", factors)