def check_vowel(char):

    if len(char) != 1:
        return "Invalid Input"

    if char.isalpha():
        if char.lower() in "aeiou":
            return "Vowel"
        else:
            return "Consonant"

    elif char.isdigit():
        return "Number"

    else:
        return "Special Character"


def main():
    character = input("Enter Character : ")

    result = check_vowel(character)

    print(result)


if __name__ == "__main__":
    main()
