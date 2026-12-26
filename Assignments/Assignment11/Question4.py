# Calculate the Reverse Number
def reverse_number(num):
    num = abs(num)
    reverse_num = 0
    while(num > 0):
        reminder = num % 10
        num = num // 10
        reverse_num = reverse_num * 10 + reminder

    return reverse_num

def main():
    num = int(input("Enter a Number :"))
    reverse_num = reverse_number(num)
    if num < 0:
        reverse_num = -reverse_num
    print(reverse_num)

if __name__ == "__main__":
    main()