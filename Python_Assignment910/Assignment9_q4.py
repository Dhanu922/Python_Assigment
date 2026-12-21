#Write a program which accepts one number and prints the cube of that number.Input: 3


def Cube(num):
    print("Cube:", num * num * num)


def main():
    num = int(input("Enter a number: "))

    Cube(num)


if __name__ == "__main__":
    main()