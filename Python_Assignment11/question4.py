#Write a program which accepts one number and prints the reverse of that number.Input: 123


def ReverseNumber(num):
    reverse = 0

    while num > 0:
        digit = num % 10
        reverse = reverse * 10 + digit
        num = num // 10

    return reverse


def main():
    num = int(input("Enter a number: "))

    result = ReverseNumber(num)

    print("Reverse:", result)


if __name__ == "__main__":
    main()