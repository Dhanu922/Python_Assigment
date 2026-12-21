#Write a program which accepts one number and prints binary equivalent.Input: 10


def Binary(num):
    return bin(num)[2:]


def main():
    num = int(input("Enter a number: "))

    result = Binary(num)

    print("Binary:", result)


if __name__ == "__main__":
    main()