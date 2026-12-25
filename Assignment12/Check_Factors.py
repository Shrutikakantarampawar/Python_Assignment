def check_factors(num):
    x = []

    for i in range(1,int(num ** 0.5) + 1):
        if num % i == 0:
            x.append(i)
            if i != int(num/i):
                x.append(int(num/i))

    return sorted(x)



def main():
    value = int(input("Enter number : "))

    result = check_factors(value)

    print("Factors of number are : ",result)


if __name__ == "__main__":
    main()
