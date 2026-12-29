#Q7. Write a program which contains one function that accepts one number from user and returns true if number is divisible by 5 otherwise return false.Input: 8

def ChkNum(num):
    if num % 5 == 0:
        return True
    else:
        return False


def main():
    num = int(input("Enter number: "))

    result = ChkNum(num)

    print(result)


if __name__ == "__main__":
    main()
