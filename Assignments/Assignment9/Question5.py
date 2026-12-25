CheckDivisibleBy3or5 = lambda num : True if(num % 3 ==0 and num % 5 == 0) else False

def main():
    GivenNum = 16
    Ans = CheckDivisibleBy3or5(GivenNum)
    if(Ans == True):
        print(GivenNum, " is Divisible by 3 and 5")
    else:
        print(GivenNum, " is not dividible by 3 and 5")

if(__name__ == "__main__"):
    main()