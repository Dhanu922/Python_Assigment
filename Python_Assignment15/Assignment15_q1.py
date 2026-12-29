#1. Write a lambda function using map() which accepts a list of numbers and returns a list of squares of each number.

Square = lambda numbers: list(map(lambda x: x * x, numbers))


def main():
    numbers = [1, 2, 3, 4, 5]

    result = Square(numbers)

    print("Square:", result)


if __name__ == "__main__":
    main()