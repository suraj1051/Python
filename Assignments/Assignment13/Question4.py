def ToBinary(Num):
    if Num == 0: return "0"

    BinaryStr = ""
    while Num > 0:
        Reminder = (Num % 2)
        BinaryStr = str(Reminder) + BinaryStr # With AI help 
        Num = Num // 2    

    return BinaryStr

def main():
    Num = int(input("Enter One Number: "))
    BinaryStr = ToBinary(Num)
    print("The Binary String for ", Num, "Is ",BinaryStr)

if __name__ == "__main__":
    main()