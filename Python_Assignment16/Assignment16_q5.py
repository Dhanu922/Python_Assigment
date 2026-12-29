#Q5. Write a program which display 10 to 1 on screen.

def Display():
    result = ""

    for i in range(10, 0, -1):
        result = result + str(i) + " "

    return result


def main():
    result = Display()

    print(result)


if __name__ == "__main__":
    main()