#Q10. Write a lambda function which accepts three numbers and returns largest number.

Largest = lambda a, b, c: max(a, b, c)


def main():
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    c = int(input("Enter third number: "))

    result = Largest(a, b, c)

    print("Largest:", result)


if __name__ == "__main__":
    main()