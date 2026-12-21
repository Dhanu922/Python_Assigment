#2. Write a program which accepts one number and prints its factors.Input: 12

def Factors(num):
    result = []

    for i in range(1, num + 1):
        if num % i == 0:
            result.append(i)

    return result


def main():
    num = int(input("Enter a number: "))

    result = Factors(num)

    print("Factors:", *result)


if __name__ == "__main__":
    main()