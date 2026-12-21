#function return another function 


def first():
    def second():
        print("Hello from second function")

    return second


def main():
    result = first()
    result()


if __name__ == "__main__":
    main()