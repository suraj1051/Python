def Summation(Values):
    Sum = 0
    for x in Values:
        Sum = Sum + x
    
    return Sum

def main():
    Data = []
    Size = int(input("Enter the number of elements : "))

    print("Please Enter the elements ")

    for i in range(Size):
        No = int(input())
        Data.append(No) 

    Ans = Summation(Data)
    print("Summation is : ", Ans)

if __name__ == "__main__":
    main()