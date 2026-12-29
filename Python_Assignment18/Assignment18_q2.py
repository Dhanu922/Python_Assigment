#Question: Write a program which accepts N numbers from user and store it into List. Return Maximum number from that List.

def MaxList(numbers):
    maximum = numbers[0]

    for i in numbers:
        if i > maximum:
            maximum = i

    return maximum


def main():
    size = int(input("Enter number of elements: "))

    numbers = []

    for i in range(size):
        num = int(input("Enter number: "))
        numbers.append(num)

    result = MaxList(numbers)

    print("Maximum number:", result)


if __name__ == "__main__":
    main()