#Q8. Write a lambda function which accepts two numbers and returns addition.

Addition = lambda a, b: a + b


def main():
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    result = Addition(a, b)

    print("Addition:", result)


if __name__ == "__main__":
    main()