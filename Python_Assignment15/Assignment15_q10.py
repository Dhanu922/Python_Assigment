#10. Write a lambda function using filter() which accepts a list of numbers and returns the count of even numbers.

Count = lambda numbers: len(list(filter(lambda x: x % 2 == 0, numbers)))


def main():
    numbers = [1, 2, 3, 4, 5, 6, 8]

    result = Count(numbers)

    print("Count of Even Numbers:", result)


if __name__ == "__main__":
    main()