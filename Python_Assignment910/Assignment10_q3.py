#Write a program which accepts one number and prints the factorial of that number.Input: 5


def Factorial(num):
    fact = 1

    for i in range(1, num + 1):
        fact = fact * i

    print("Factorial:", fact)


def main():
    num = int(input("Enter a number: "))

    Factorial(num)


if __name__ == "__main__":
    main()