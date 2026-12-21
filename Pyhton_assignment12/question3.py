#3. Write a program which accepts two numbers and prints addition, subtraction, multiplication and division.Input: 10 and 5


def Calculate(a, b):
    add = a + b
    sub = a - b
    mul = a * b
    div = a / b

    return add, sub, mul, div


def main():
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))

    result = Calculate(num1, num2)

    print("Addition:", result[0])
    print("Subtraction:", result[1])
    print("Multiplication:", result[2])
    print("Division:", result[3])


if __name__ == "__main__":
    main()