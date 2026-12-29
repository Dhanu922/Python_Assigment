#Q2. Write a lambda function which accepts one number and returns cube of that number.

Cube = lambda n: n * n * n


def main():
    num = int(input("Enter a number: "))

    result = Cube(num)

    print("Cube:", result)


if __name__ == "__main__":
    main()