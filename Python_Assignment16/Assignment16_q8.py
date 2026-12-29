#Q8. Write a program which accepts number from user and print that number of "*" on screen.Input: 5

def Display(num):
    return "* " * num


def main():
    num = int(input("Enter number: "))

    result = Display(num)

    print(result)


if __name__ == "__main__":
    main()