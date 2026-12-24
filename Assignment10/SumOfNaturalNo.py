def FindSum(No1) :
    Sum = 0
    for i in range(1,No1+1):
        Sum = Sum + i

    return Sum

def main():
    Value1 = int(input("Enetr a Number : "))
    Result = FindSum(Value1)
    print("Sum of First N natural number is : ",Result)

if __name__ == "__main__":
    main()