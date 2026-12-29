#4. Write a lambda function using reduce() which accepts a list of numbers and returns the addition of all elements.

from functools import reduce

Addition = lambda numbers: reduce(lambda a, b: a + b, numbers)


def main():
    numbers = [1, 2, 3, 4, 5]

    result = Addition(numbers)

    print("Addition:", result)


if __name__ == "__main__":
    main()