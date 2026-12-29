#7. Write a lambda function using filter() which accepts a list of strings and returns a list of strings having length greater than 5.

Length = lambda words: list(filter(lambda x: len(x) > 5, words))


def main():
    words = ["Python", "Java", "Programming", "C++", "Flutter"]

    result = Length(words)

    print("Strings:", result)


if __name__ == "__main__":
    main()