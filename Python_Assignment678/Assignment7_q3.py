#global and local keyword 
x = 10


def update():
    global x
    x = 100


def main():
    print("Before:", x)

    update()

    print("After:", x)


if __name__ == "__main__":
    main()