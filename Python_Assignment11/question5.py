#Write a program which accepts one number and checks whether it is palindrome or not.Input: 121


def CheckPalindrome(num):
    original = num
    reverse = 0

    while num > 0:
        digit = num % 10
        reverse = reverse * 10 + digit
        num = num // 10

    if original == reverse:
        return "Palindrome"
    else:
        return "Not Palindrome"


def main():
    num = int(input("Enter a number: "))

    result = CheckPalindrome(num)

    print(result)


if __name__ == "__main__":
    main()