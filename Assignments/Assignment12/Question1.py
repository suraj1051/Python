def IsVowel(Char):
    Vowels = ('a', 'e', 'i', 'o', 'u')
    return Char.lower() in Vowels

def main():
    Char = input("Enter a character: ")
    if len(Char) != 1:
        print("Please enter a single character.")
        return

    if IsVowel(Char):
        print(Char, "is a vowel.")
    else:
        print(Char, "is not a vowel.")

if __name__ == "__main__":
    main()