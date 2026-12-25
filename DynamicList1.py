def main():
    Data = []
    Size = int(input("Enter the number of elements"))

    print("Please Enter the elements")

    for i in range(Size):
        No = int(input())
        Data.append(No) 

    print("User Entered Data", Data)


if __name__ == "__main__":
    main()