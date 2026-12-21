#3. Write a program which accepts one number and prints the square of that number.Input: 5


def Square(num):
    print("Square:", num * num)


def main():
    num = int(input("Enter a number: "))

    Square(num)


if __name__ == "__main__":
    main()