import sys


def morse() -> None:
    """
    Create a morse code from the user string
    """
    if len(sys.argv) != 2:
        raise AssertionError("the arguments are bad")
    MORSE_CODE_DICT = {
        'A': '.-', 'B': '-...',
        'C': '-.-.', 'D': '-..', 'E': '.',
        'F': '..-.', 'G': '--.', 'H': '....',
        'I': '..', 'J': '.---', 'K': '-.-',
        'L': '.-..', 'M': '--', 'N': '-.',
        'O': '---', 'P': '.--.', 'Q': '--.-',
        'R': '.-.', 'S': '...', 'T': '-',
        'U': '..-', 'V': '...-', 'W': '.--',
        'X': '-..-', 'Y': '-.--', 'Z': '--..',
        '1': '.----', '2': '..---', '3': '...--',
        '4': '....-', '5': '.....', '6': '-....',
        '7': '--...', '8': '---..', '9': '----.',
        '0': '-----', " ": "/"}
    morsetxt = sys.argv[1]
    morsetxt = morsetxt.upper()
    final = []
    for letter in morsetxt:
        try:
            final.append(MORSE_CODE_DICT[letter])
        except KeyError:
            raise AssertionError("the arguments are bad")
    print(" ".join(final))


def main() -> None:
    """Main function that runs the text translater."""
    try:
        morse()
    except AssertionError as e:
        print(f"AssertionError: {e}")
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
