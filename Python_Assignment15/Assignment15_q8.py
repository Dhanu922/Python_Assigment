#8. Write a lambda function using filter() which accepts a list of numbers and returns a list of numbers divisible by both 3 and 5.

Divisible = lambda numbers: list(filter(lambda x: x % 3 == 0 and x % 5 == 0, numbers))


def main():
    numbers = [10, 15, 20, 30, 45, 50]

    result = Divisible(numbers)

    print("Divisible Numbers:", result)


if __name__ == "__main__":
    main()