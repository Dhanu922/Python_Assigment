#Q1. Create one module named as Arithmetic which contains 4 functions as Add() for addition, Sub() for subtraction, Mult() for multiplication and Div() for division. All functions accept two parameters as number and perform the operation. Write a Python program which call all the functions from Arithmetic module by accepting the parameters from user.

import Arithmetic


def main():
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))

    result1 = Arithmetic.Add(num1, num2)
    result2 = Arithmetic.Sub(num1, num2)
    result3 = Arithmetic.Mult(num1, num2)
    result4 = Arithmetic.Div(num1, num2)

    print("Addition:", result1)
    print("Subtraction:", result2)
    print("Multiplication:", result3)
    print("Division:", result4)


if __name__ == "__main__":
    main()