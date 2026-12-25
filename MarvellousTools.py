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


def ReduceX(Task, Elements):
    Result  = 0
    for no in Elements:
        Result = Task(Result,no)

    return Result