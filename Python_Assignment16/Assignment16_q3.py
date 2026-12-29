#Q3. Write a program which contains one function named as Add() which accepts two numbers from user and return addition of that two numbers.Input: 11 5

def Add(a, b):
    return a + b


def main():
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))

    result = Add(num1, num2)

    print("Addition:", result)


if __name__ == "__main__":
    main()