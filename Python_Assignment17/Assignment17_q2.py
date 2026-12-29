#Q2. Write a program which accepts one number and displays below pattern.Input: 5
#*  *  *  *  *
#*  *  *  *  *
#*  *  *  *  *
#*  *  *  *  *
#*  *  *  *  *

def Pattern(num):
    result = ""

    for i in range(num):
        result = result + "* " * num + "\n"

    return result


def main():
    num = int(input("Enter number: "))

    result = Pattern(num)

    print(result)


if __name__ == "__main__":
    main()