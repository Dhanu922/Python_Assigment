#Question: Write a program which accepts N numbers from user and store it into List. Return Minimum number from that List.

def MinList(numbers):
    minimum = numbers[0]

    for i in numbers:
        if i < minimum:
            minimum = i

    return minimum


def main():
    size = int(input("Enter number of elements: "))

    numbers = []

    for i in range(size):
        num = int(input("Enter number: "))
        numbers.append(num)

    result = MinList(numbers)

    print("Minimum number:", result)


if __name__ == "__main__":
    main()