#Write a program which accepts one number and prints the count of digits in that number.Input: 7521


def CountDigits(num):
    count = 0

    while num > 0:
        num = num // 10
        count = count + 1

    return count


def main():
    num = int(input("Enter a number: "))

    result = CountDigits(num)

    print("Count of digits:", result)


if __name__ == "__main__":
    main()