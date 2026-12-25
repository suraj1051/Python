def Summation(Values):
    Sum = 0
    for x in Values:
        Sum = Sum + x
    
    print("Summation is equal to : ", Sum)

def main():
    Data = []
    Size = int(input("Enter the number of elements : "))

    print("Please Enter the elements ")

    for i in range(Size):
        No = int(input())
        Data.append(No) 

    Summation(Data)

if __name__ == "__main__":
    main()