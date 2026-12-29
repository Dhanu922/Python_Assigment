#Q3. Write a lambda function which accepts two numbers and returns maximum number.

Maximum = lambda a, b: a if a > b else b


def main():
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    result = Maximum(a, b)

    print("Maximum:", result)


if __name__ == "__main__":
    main()