#4. Write a program which accepts one number and prints that many numbers starting from 1.Input: 5


def DisplayNumbers(num):
    result = []

    for i in range(1, num + 1):
        result.append(i)

    return result


def main():
    num = int(input("Enter a number: "))

    result = DisplayNumbers(num)

    print(*result)


if __name__ == "__main__":
    main()