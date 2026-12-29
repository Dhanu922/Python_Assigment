#Q9. Write a lambda function which accepts two numbers and returns multiplication.

Multiplication = lambda a, b: a * b


def main():
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    result = Multiplication(a, b)

    print("Multiplication:", result)


if __name__ == "__main__":
    main()