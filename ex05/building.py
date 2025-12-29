import sys


def count_char(text):
    """
    This function count different types of characters

    Args:
        text(str): The input text

    Returns:
        None
    """
    total_count = len(text)
    upper_count = 0
    lower_count = 0
    punctuation_count = 0
    space_count = 0
    digit_count = 0

    for char in text:

        if char.isupper():
            upper_count += 1
        elif char.islower():
            lower_count += 1
        elif char in """!"#$%&'()*+,-./:;<=>?@[\\]^_`{|}~'""":
            punctuation_count += 1
        elif char.isspace():
            space_count += 1
        elif char.isdigit():
            digit_count += 1

    print(f"The text contains {total_count} characters:")
    print(f"{upper_count} upper letters")
    print(f"{lower_count} lower letters")
    print(f"{punctuation_count} punctuation marks")
    print(f"{space_count} spaces")
    print(f"{digit_count} digits")


def main():
    """
    Docstring for main checks if the text is provided as an argument
    if not provided, it asks for it

    Args:
        None

    Returns:
        None
    """

    input_text = ""

    try:
        assert len(sys.argv) < 3, "more than one argument is provided"

        if len(sys.argv) < 2 or sys.argv[1] is None:
            input_text = input("What is the text to count?\n")
            input_text += "\n"

        else:
            input_text = sys.argv[1]

        count_char(input_text)

    except AssertionError as e:
        print("AssertionError:", e)
    except KeyboardInterrupt:
        pass
    except EOFError:
        pass


if __name__ == "__main__":
    main()
