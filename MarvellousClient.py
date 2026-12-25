from MarvellousTools import *

CheckEven = lambda Num : (Num % 2 == 0)
Increment = lambda No : No + 1
Addition = lambda No1, No2 : No1 + No2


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