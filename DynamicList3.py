def main():
    Data = []
    Size = int(input("Enter the number of elements : "))

    print("Please Enter the elements ")

    for i in range(Size):
        No = int(input())
        Data.append(No) 

    Sum = 0
    for x in Data:
        Sum = Sum + x

    print("Summation is equal to : ", Sum)

if __name__ == "__main__":
    main()