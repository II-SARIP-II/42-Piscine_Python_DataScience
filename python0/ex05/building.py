import string
import sys


def building() -> None:
    """
    Analyse the string passed by the user
    """
    if len(sys.argv) > 2:
        raise AssertionError("more than one argument is provided")
    if len(sys.argv) < 2 or len(sys.argv[1]) == 0:
        print("What is the text to count?")
        txt = sys.stdin.readline()
    else:
        txt = sys.argv[1]
    lenstr = len(txt)
    uppercase = sum(1 for i in txt if i.isupper())
    lowercase = sum(1 for i in txt if i.islower())
    punc = sum(1 for i in txt if i in string.punctuation)
    spaces = sum(1 for i in txt if i.isspace())
    digit = sum(1 for i in txt if i.isdigit())
    final = f"""The text contains {lenstr} characters:
{uppercase} upper letters
{lowercase} lower letters
{punc} punctuation marks
{spaces} spaces
{digit} digits"""
    print(final, flush=True)


def main() -> None:
    """Main function that runs the text analyzer."""
    try:
        building()
    except AssertionError as e:
        print(f"AssertionError: {e}")
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
