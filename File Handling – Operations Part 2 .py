def write_to_file(filename, text):
    with open(filename, "w") as file:
        file.write(text)


def append_to_file(filename, text):
    with open(filename, "a") as file:
        file.write("\n" + text)


def analyze_file(filename):
    with open(filename, "r") as file:
        content = file.read()
        words = content.split()
        characters = len(content)

    return len(words), characters


def search_word(filename, word):
    with open(filename, "r") as file:
        return word in file.read()


def main():
    filename = "data.txt"

    try:
        write_to_file(filename, "Python file handling is powerful.")
        append_to_file(filename, "Advanced programs use clean structure.")

        words, characters = analyze_file(filename)
        print(f"Word count: {words}")
        print(f"Character count: {characters}")

        search = "Python"
        if search_word(filename, search):
            print(f"'{search}' found in file.")
        else:
            print(f"'{search}' not found.")

    except Exception as e:
        print(f"Error occurred: {e}")


if __name__ == "__main__":
    main()
