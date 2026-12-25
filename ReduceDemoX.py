from functools import reduce

CheckEven = lambda No : No % 2 == 0

Increment = lambda No : No + 1

Addition = lambda A, B : A + B


def main():
    Data = [1,2,3,4,5,6]

    print("Input Data : ", Data)

    FData = list(filter(CheckEven, Data))

    print("Filtered Data : ", FData)

    MData = list(map(Increment, FData))

    print("Mapped Data : ", MData)

    RData = reduce(Addition, MData)
    print("Reduced Data ", RData)


if(__name__ == "__main__"):
    main()