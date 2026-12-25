def CheckEven(No):
    if(No % 2 == 0):
        return True
    else:
        return False
        
isEven = CheckEven(12)
print(isEven)

if(isEven):
    print("Number is Even")
else:
    print("Number is Odd")
