#Q9. Write a program which accepts number from user and return number of digits in that number.Input: 5187934

def CountDigits(num):
    count = 0

    while num > 0:
        count = count + 1
        num = num // 10

    return count


def main():
    num = int(input("Enter number: "))

    result = CountDigits(num)

    print("Number of digits:", result)


if __name__ == "__main__":
    main()