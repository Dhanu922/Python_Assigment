#Q4. Write a lambda function which accepts two numbers and returns minimum number.

Minimum = lambda a, b: a if a < b else b


def main():
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    result = Minimum(a, b)

    print("Minimum:", result)


if __name__ == "__main__":
    main()