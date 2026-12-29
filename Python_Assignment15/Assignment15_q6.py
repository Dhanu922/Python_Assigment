#6. Write a lambda function using reduce() which accepts a list of numbers and returns the minimum element.

from functools import reduce

Minimum = lambda numbers: reduce(lambda a, b: a if a < b else b, numbers)


def main():
    numbers = [10, 20, 30, 40, 50]

    result = Minimum(numbers)

    print("Minimum:", result)


if __name__ == "__main__":
    main()