from Arithmetic import *

def main():
    value1 = int(input("Enter first number : "))
    value2 = int(input("Enter Second number : "))

    result = Add(value1,value2)
    print("Addition is : ",result)

    result = Sub(value1,value2)
    print("Substraction is : ",result)

    result = Mult(value1,value2)
    print("Multiplication is : ",result)

    result = Div(value1,value2)
    print("division is : ",result)

if __name__ == "__main__":
    main()