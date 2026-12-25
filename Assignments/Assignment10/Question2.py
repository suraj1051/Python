def main():
    Num = int(input("Enter Number : "))
    sumOfNaturalNumbers = 0
    for i in range(Num + 1):
        sumOfNaturalNumbers += i
    print("Sum of Natural Numbers up to the given number is : ", sumOfNaturalNumbers)

if __name__ == "__main__":
    main()