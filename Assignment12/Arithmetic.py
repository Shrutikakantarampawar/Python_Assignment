def addition(No1,No2):
    return No1 + No2

def substraction(No1,No2):
    return No1 - No2

def multiplication(No1,No2):
    return No1 * No2

def division(No1,No2):
    return No1 / No2

def main() : 
    value1 = int(input("Enter first number : "))
    value2 = int(input("Enter second number : "))
    result = addition(value1,value2)
    print("Addition is : ",result)
    result = substraction(value1,value2)
    print("Substraction is : ",result)
    result = multiplication(value1,value2)
    print("Multiplication is : ",result)
    result = division(value1,value2)
    print("Division is : ",result)

if __name__ == "__main__" :
    main()