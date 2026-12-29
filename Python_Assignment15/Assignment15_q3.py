#3. Write a lambda function using filter() which accepts a list of numbers and returns a list of odd numbers.

Odd = lambda numbers: list(filter(lambda x: x % 2 != 0, numbers))


def main():
    numbers = [1, 2, 3, 4, 5, 6]

    result = Odd(numbers)

    print("Odd Numbers:", result)


if __name__ == "__main__":
    main()