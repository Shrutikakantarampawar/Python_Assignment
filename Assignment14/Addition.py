Addition = lambda A,B : A + B

def main():
    value1 = int(input("Enter first number : "))
    value2 = int(input("Enter second number : "))
    result = Addition(value1,value2)
    print("Addition is : ",result)

if __name__ == "__main__" :
    main()