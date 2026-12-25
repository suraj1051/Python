# Function with parameters is a user-defined function that takes two input parameters,
# performs a specific operation using those parameters, and returns the result. 

# Here below is the example of a function with parameters that perform addition of two numbers.
def AdditionWithParameters(Values1, Values2):
    return Values1 + Values2    

def WithoutParameters():
    # Function without parameters is a user-defined function that does not take any 
    # input parameters.
    # It performs a specific operation and returns the result. 
    print("This is a function without parameters.")

def main():
    No1 = int(input("Enter first number: "))
    No2 = int(input("Enter second number: "))
    Result = AdditionWithParameters(No1, No2)
    print("Addition is: ",Result)   

    WithoutParameters()

if __name__ == "__main__":
    main()
    

