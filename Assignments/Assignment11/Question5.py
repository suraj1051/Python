def func(num):
    original_num = num
    rev = 0
    while num > 0:
        rem = num % 10
        num = num // 10
        rev = rev * 10 + rem
        
    return rev == original_num

def main():
    num = int(input("Enter a number: "))
    isPalindrome = func(num)
    
    if isPalindrome:
        print(num, "is a palindrome number")
    else:
        print(num, "is not a palindrome number")

if __name__ == "__main__":
    main()