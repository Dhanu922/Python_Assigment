#Q1. Write a lambda function which accepts one number and returns square of that number.

Square = lambda n: n * n


def main():
    num = int(input("Enter a number: "))

    result = Square(num)

    print("Square:", result)


if __name__ == "__main__":
    main()