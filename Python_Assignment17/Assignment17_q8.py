#Q8. Write a program which accepts one number and displays below pattern.Input: 5

def Pattern(num):
    result = ""

    for i in range(1, num + 1):
        for j in range(1, i + 1):
            result = result + str(j) + " "

        result = result + "\n"

    return result


def main():
    num = int(input("Enter number: "))

    result = Pattern(num)

    print(result)


if __name__ == "__main__":
    main()