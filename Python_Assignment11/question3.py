#Write a program which accepts one number and prints the sum of digits.Input: 123


def SumDigits(num):
    total = 0

    while num > 0:
        digit = num % 10
        total = total + digit
        num = num // 10

    return total


def main():
    num = int(input("Enter a number: "))

    result = SumDigits(num)

    print("Sum of digits:", result)


if __name__ == "__main__":
    main()