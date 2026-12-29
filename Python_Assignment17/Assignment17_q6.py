#Q6. Write a program which accepts one number and displays below pattern.Input: 5

def Pattern(num):
    result = ""

    for i in range(num, 0, -1):
        result = result + "* " * i + "\n"

    return result


def main():
    num = int(input("Enter number: "))

    result = Pattern(num)

    print(result)


if __name__ == "__main__":
    main()