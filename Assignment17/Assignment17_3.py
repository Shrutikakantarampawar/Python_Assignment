def find_factorial(number):
    fact = 1
    if number == 0:
        return 1
    elif number < 0 :
        return "Invalid input"
    
    for i in range(1,number+1):
        fact = fact * i

    return fact


def main():
    value = int(input("Enter number : "))
    result = find_factorial(value)
    print("Factorial is : ",result)

main()
