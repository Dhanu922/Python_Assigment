#1. Write a program which accepts length and width of rectangle and prints area.
#Formula: Area = Length × Width
#Input: Length = 10, Width = 5


def Area(length, width):
    return length * width


def main():
    result=Area(10, 5)
    print("Area of Rectangle:",result)


if __name__ == "__main__":
    main()