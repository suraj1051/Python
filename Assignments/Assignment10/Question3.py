def main():
    Num = int(input("Enter Number : "))
    factorial = 1
    for i in range(Num, 0, -1):
        factorial *= i
    print("Factorial of the given number is : ", factorial)

if __name__ == "__main__":
    main()