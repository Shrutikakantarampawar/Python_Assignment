def find_factorial(number):
    fact = 1
    for i  in range(2,number + 1):
        fact = fact * i

    return fact

def main():
    value = int(input("Enter a Number : "))
    result = find_factorial(value)
    print("Factorial is :  ",result)

if __name__ == "__main__":
    main()
