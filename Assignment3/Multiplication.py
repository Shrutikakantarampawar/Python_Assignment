def Multiplication(No1,No2):
    Result = No1*No2
    return  Result

def main():
    Value1 = int(input("Enter First Number : "))
    Value2 = int(input("Enter Second Number : "))

    Ans = Multiplication(Value1,Value2)

    print("Multiplication is : ",Ans)

if __name__ == "__main__" :
    main()