def CheckEven(Num):
    return (Num % 2 == 0)

def FilterX(Task, Elements):
    Result = list()

    for no in Elements:
        Ret = Task(no)
        if(Ret == True):
            Result.append(no)

    return Result


def main():
    Data = [1,2,3,4,5,6]

    print("Input Data ", Data)

    FData = list(FilterX(CheckEven, Data))

    print("Data After Filter ", FData)



if __name__ == "__main__":
    main()