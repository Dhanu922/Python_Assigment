#Write a program which accepts one number and prints all odd numbers till that number.Input: 10


def OddNumbers(num):
    for i in range(1, num + 1):
        if i % 2 != 0:
            print(i, end=" ")


def main():
    num = int(input("Enter a number: "))

    OddNumbers(num)


if __name__ == "__main__":
    main()