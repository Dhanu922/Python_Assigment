#Q7. Write a lambda function which accepts one number and returns True if divisible by 5.

Check = lambda n: n % 5 == 0


def main():
    num = int(input("Enter a number: "))

    result = Check(num)

    print(result)


if __name__ == "__main__":
    main()