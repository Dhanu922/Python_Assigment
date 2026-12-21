#Write a program which accepts one number and prints the multiplication table of that number.Input: 4


def Table(num):
    for i in range(1, 11):
        print(num * i, end=" ")


def main():
    num = int(input("Enter a number: "))

    Table(num)


if __name__ == "__main__":
    main()