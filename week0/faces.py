# CS50P problem set 0 - Making Faces (2026-11-26)
# replace :) with 🙂 and :( with a sad face


def main():
    text = input()
    print(convert(text))


def convert(text):
    return text.replace(":)", "🙂").replace(":(", "😢")


main()
