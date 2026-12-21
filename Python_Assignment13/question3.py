#Write a program which accepts one number and checks whether it is perfect number or not.Input: 6



def CheckPerfect(num):
    total = 0

    for i in range(1, num):
        if num % i == 0:
            total = total + i

    if total == num:
        return "Perfect Number"
    else:
        return "Not a Perfect Number"


def main():
    num = int(input("Enter a number: "))

    result = CheckPerfect(num)

    print(result)


if __name__ == "__main__":
    main()