#9. Write a lambda function using reduce() which accepts a list of numbers and returns the product of all elements.

from functools import reduce

Product = lambda numbers: reduce(lambda a, b: a * b, numbers)


def main():
    numbers = [1, 2, 3, 4, 5]

    result = Product(numbers)

    print("Product:", result)


if __name__ == "__main__":
    main()