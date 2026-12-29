#Q5. Write a program which accepts one number from user and checks whether number is prime or not.Input: 5

def ChkPrime(num):
    count = 0

    for i in range(1, num + 1):
        if num % i == 0:
            count = count + 1

    if count == 2:
        return "It is Prime Number"
    else:
        return "It is Not Prime Number"


def main():
    num = int(input("Enter number: "))

    result = ChkPrime(num)

    print(result)


if __name__ == "__main__":
    main()