#Write a program which accepts one number and prints all even numbers till that number.Input: 10


def EvenNumbers(num):
    for i in range(2, num + 1):
        if i % 2 == 0:
            print(i, end=" ")


def main():
    num = int(input("Enter a number: "))

    EvenNumbers(num)


if __name__ == "__main__":
    main()