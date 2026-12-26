def CalculateSumOfDigit(num):
    if num < 0: num = abs(num)
    sumOfDigits = 0
    while num > 0:
        Reminder = (num % 10)
        num = (num // 10)
        sumOfDigits = sumOfDigits + Reminder
    return sumOfDigits

def main():
    num = int(input("Enter a number: "))
    print("Sum of digits of ", num , "is : ", CalculateSumOfDigit(num))

if __name__ == "__main__":
    main()

