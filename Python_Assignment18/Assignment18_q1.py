#Question: Write a program which accepts N numbers from user and store it into List. Return addition of all elements from that List.

def AddList(numbers):
    total = 0

    for i in numbers:
        total = total + i

    return total


def main():
    size = int(input("Enter number of elements: "))

    numbers = []

    for i in range(size):
        num = int(input("Enter number: "))
        numbers.append(num)

    result = AddList(numbers)

    print("Addition:", result)


if __name__ == "__main__":
    main()