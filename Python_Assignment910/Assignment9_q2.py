#2. Write a program containing one function ChkGreater() that accepts two numbers and prints the greater number.

def ChkGreater(a, b):
    if a > b:
        print(a, "is greater")
    elif b > a:
        print(b, "is greater")
    else:
        print("Both numbers are equal")


def main():
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))

    ChkGreater(num1, num2)


if __name__ == "__main__":
    main()