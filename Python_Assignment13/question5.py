#Check Grade Based on Marks
#Conditions from assignment:
#Marks	Grade
#75 or above	Distinction
#60 or above	First Class
#50 or above	Second Class
#Below 50	Fail


def CheckGrade(marks):
    if marks >= 75:
        return "Distinction"
    elif marks >= 60:
        return "First Class"
    elif marks >= 50:
        return "Second Class"
    else:
        return "Fail"


def main():
    marks = int(input("Enter marks: "))

    result = CheckGrade(marks)

    print("Grade:", result)


if __name__ == "__main__":
    main()