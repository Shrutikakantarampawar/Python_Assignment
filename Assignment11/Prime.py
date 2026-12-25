def check_prime(number):

    if number <= 1:
        return False

    for i in range(2, int(number ** 0.5) + 1):
        if number % i == 0:
            return False

    return True


def main():
    value = int(input("Enter a number: "))

    if check_prime(value):
        print("Number is Prime")
    else:
        print("Number is Not Prime")


if __name__ == "__main__":
    main()