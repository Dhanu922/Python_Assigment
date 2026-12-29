#Q3. Write a program which accepts one number from user and returns its factorial.Input: 5

def Factorial(num):
    fact = 1

    for i in range(1, num + 1):
        fact = fact * i

    return fact


def main():
    num = int(input("Enter number: "))

    result = Factorial(num)

    print("Factorial:", result)


if __name__ == "__main__":
    main()