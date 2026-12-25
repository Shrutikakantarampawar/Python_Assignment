def binary_equivalent(num):
    binary = 0
    place = 1

    while num > 0:
        remainder = num % 2
        binary = binary + (remainder * place)
        place = place * 10
        num = num // 2

    return binary


def main():
    value = int(input("Enter a number: "))
    result = binary_equivalent(value)
    print("Binary equivalent is:", result)


if __name__ == "__main__":
    main()