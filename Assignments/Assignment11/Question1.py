
def IsPrime(Num):
    if Num <= 1:
        return False
    for i in range(2, int(Num / 2) + 1):
        if Num % i == 0:
            return False
    return True


def main():
    Num = int(input("Enter Number : "))
    if IsPrime(Num):
        print(Num, "is a prime number")
    else:
        print(Num, "is not a prime number")

if __name__ == "__main__":
    main()