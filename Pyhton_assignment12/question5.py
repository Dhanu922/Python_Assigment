#5. Write a program which accepts one number and prints that many numbers in reverse order.Input: 5


def DisplayReverse(num):
    result = []

    for i in range(num, 0, -1):
        result.append(i)

    return result


def main():
    num = int(input("Enter a number: "))

    result = DisplayReverse(num)

    print(*result)


if __name__ == "__main__":
    main()