#Write a program which accepts one number and checks whether it is prime or not.Input: 11


def CheckPrime(num):
    count = 0

    for i in range(1, num + 1):
        if num % i == 0:
            count = count + 1

    if count == 2:
        return "Prime Number"
    else:
        return "Not a Prime Number"


def main():
    num = int(input("Enter a number: "))

    result = CheckPrime(num)

    print(result)


if __name__ == "__main__":
    main()