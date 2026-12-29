#2. Write a lambda function using filter() which accepts a list of numbers and returns a list of even numbers.

Even = lambda numbers: list(filter(lambda x: x % 2 == 0, numbers))


def main():
    numbers = [1, 2, 3, 4, 5, 6]

    result = Even(numbers)

    print("Even Numbers:", result)


if __name__ == "__main__":
    main()