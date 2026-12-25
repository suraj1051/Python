# User defined functions is the function that is defined by the user to perform a specific task. It can take input parameters, perform operations, and return output values. User-defined functions help in organizing code, making it reusable, and improving readability.

def Multiplication(Values1, Values2):
    return Values1 * Values2

def main():
    try:
        
    No1 = int(input("Enter first number: "))
    No2 = int(input("Enter second number: "))
    Result = Multiplication(No1, No2)
    print("Multiplication is: ",Result)

if __name__ == "__main__":
    main()