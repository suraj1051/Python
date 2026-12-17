import Arithmetic

def main():

    Value1 = int(input("Enter First Number: "))
    Value2 = int(input("Enter First Number: "))

    Ans = Arithmetic.Addition(Value1, Value2)
    print("Addition is : ",Ans)

    Ans = Arithmetic.Substraction(Value1, Value2)
    print("Substraction is : ",Ans)

if __name__ == "__main__":
    main()