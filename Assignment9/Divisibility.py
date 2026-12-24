def ChkDivisibility(No1):
    if ((No1%3 == 0) and (No1%5 == 0)):
        return True

def main():
    Value1 = int(input("Enetr a numbner : "))
    Result = ChkDivisibility(Value1)
    if Result :
        print("Number is divisible by 3 and 5")
    else :
        print("Number is not divisible by 3 and 5")

if __name__ == "__main__":
    main()