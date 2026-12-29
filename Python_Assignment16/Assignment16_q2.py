#Q2. Write a program which contains one function named as ChkNum() which accepts one parameter as number. If number is even then it should display "Even number" otherwise display "Odd number" on console. input 11

def ChkNum(num):
    if num % 2 == 0:
        return "Even Number"
    else:
        return "Odd Number"


def main():
    num = int(input("Enter number: "))

    result = ChkNum(num)

    print(result)


if __name__ == "__main__":
    main()