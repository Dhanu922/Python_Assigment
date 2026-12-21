#Write a program which accepts one number and prints the sum of first N natural numbers.Input: 5


def Sum(num):
    total = 0

    for i in range(1, num + 1):
        total = total + i

    print("Sum:", total)


def main():
    num = int(input("Enter a number: "))

    Sum(num)


if __name__ == "__main__":
    main()