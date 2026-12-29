#Q6. Write a lambda function which accepts one number and returns True if number is odd otherwise False.

Odd = lambda n: n % 2 != 0


def main():
    num = int(input("Enter a number: "))

    result = Odd(num)

    print(result)


if __name__ == "__main__":
    main()