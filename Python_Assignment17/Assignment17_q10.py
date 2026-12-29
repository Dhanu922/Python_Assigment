#Q10. Write a program which accepts number from user and return addition of digits in that number.Input: 5187934


def SumDigits(num):
    total = 0

    while num > 0:
        digit = num % 10
        total = total + digit
        num = num // 10

    return total


def main():
    num = int(input("Enter number: "))

    result = SumDigits(num)

    print("Addition of digits:", result)


if __name__ == "__main__":
    main()