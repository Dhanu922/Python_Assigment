#Q4. Write a program which accepts one number from user and returns addition of its factors.Input: 12

def SumFactors(num):
    total = 0

    for i in range(1, num):
        if num % i == 0:
            total = total + i

    return total


def main():
    num = int(input("Enter number: "))

    result = SumFactors(num)

    print("Addition of factors:", result)


if __name__ == "__main__":
    main()