#Q10. Write a program which accepts name from user and display length of its name.Input: Marvellous

def DisplayLength(name):
    return len(name)


def main():
    name = input("Enter name: ")

    result = DisplayLength(name)

    print("Length:", result)


if __name__ == "__main__":
    main()