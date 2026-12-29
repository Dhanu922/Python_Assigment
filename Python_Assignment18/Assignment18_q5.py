#Question: Write a program which accepts N numbers from user and store it into List. Return addition of all prime numbers from that List. Main python file should accept N numbers from user and pass each number to ChkPrime() function which is part of our user defined module named as MarvellousNum. Name of the function from main python file should be ListPrime().

import MarvellousNum


def ListPrime(numbers):
    total = 0

    for i in numbers:
        if MarvellousNum.ChkPrime(i):
            total = total + i

    return total


def main():
    size = int(input("Enter number of elements: "))

    numbers = []

    for i in range(size):
        num = int(input("Enter number: "))
        numbers.append(num)

    result = ListPrime(numbers)

    print("Addition of prime numbers:", result)


if __name__ == "__main__":
    main()