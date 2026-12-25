from sys import getsizeof

def InputValInfo(Val):
    print("Data Type of a value: ", type(Val))
    print("Memory Addrees of a value: ", id(Val))
    print("Size in byte of a value: ", getsizeof(Val))

def main():
    Param = input("Enter Any value: ")
    InputValInfo(Param)

if __name__ == "__main__":
    main()