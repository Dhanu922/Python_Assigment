#1. Write a program which accepts one character and checks whether it is vowel or consonant.Input: a

def CheckVowel(char):
    if char in "aeiou":
        return "Vowel"
    else:
        return "Consonant"


def main():
    char = input("Enter a character: ")

    result = CheckVowel(char.lower())

    print(result)


if __name__ == "__main__":
    main()