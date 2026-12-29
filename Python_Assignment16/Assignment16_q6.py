#Q6. Write a program which accepts number from user and check whether that number is positive or negative or zero.Input: 11

def ChkNum(num):
    if num > 0:
        return "Positive Number"
    elif num < 0:
        return "Negative Number"
    else:
        return "Zero"


def main():
    num = int(input("Enter number: "))

    result = ChkNum(num)

    print(result)


if __name__ == "__main__":
    main()