def PrintEvenNumbers(num):
    for i in range(2,num+1,2):
        print(i)

def PrintOddNumbers(num):
    for i in range(1,num+1,2):
        print(i)


def main():
    Num = int(input("Enter Number : "))
    PrintEvenNumbers(Num)
    PrintOddNumbers(Num)
    
if __name__ == "__main__":
    main()