#Q9. Write a program which display first 10 even numbers on screen.

def Display():
    result = ""

    for i in range(2, 21, 2):
        result = result + str(i) + " "

    return result


def main():
    result = Display()

    print(result)


if __name__ == "__main__":
    main()