def CheckEven(Num):
    return (Num % 2 == 0)

def Increment(No):
    return No + 1

def Addition(No1, No2):
    return No1 + No2


def FilterX(Task, Elements):
    Result = list()

    for no in Elements:
        Ret = Task(no)
        if(Ret == True):
            Result.append(no)

    return Result


def MapX(Task, Elements):
    Result = []

    for no in Elements:
        Ret = Task(no)
        Result.append(Ret)

    return Result

# [3, 5, 7, 9]
def ReduceX(Task, Elements):
    Result  = 0
    for no in Elements:
        Result = Task(Result,no)

    return Result


def main():
    Data = [1,2,3,4,5,6,7,8,9]

    print("Input Data ", Data)

    FData = list(FilterX(CheckEven, Data))

    print("Data After Filter :", FData)

    MData = list(MapX(Increment, FData)) # 2,4,6,8
    
    print("Data After Map :", MData) # 3, 5, 7, 9

    RData = ReduceX(Addition, MData)
    
    print("Data After Reduce :", RData)



if __name__ == "__main__":
    main()