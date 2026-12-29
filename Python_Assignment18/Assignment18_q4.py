#Question: Write a program which accepts N numbers from user and store it into List. Accept one another number from user and return frequency of that number from List.

def Frequency(numbers, search):
    count = 0

    for i in numbers:
        if i == search:
            count = count + 1

    return count


def main():
    size = int(input("Enter number of elements: "))

    numbers = []

    for i in range(size):
        num = int(input("Enter number: "))
        numbers.append(num)

    search = int(input("Enter number to search: "))

    result = Frequency(numbers, search)

    print("Frequency:", result)


if __name__ == "__main__":
    main()