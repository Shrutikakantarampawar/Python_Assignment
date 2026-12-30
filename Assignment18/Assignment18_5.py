from MarvellousNum import ChkPrime

def ListPrime(X):
    Total = 0
    for no in X :
        if ChkPrime(no):
            Total = Total + no

    return Total

    

def main():
    Data = []
    size = int(input("How many elements you want to enter : "))
    for i in range(1,size +1):
        value = int(input("Enter element : "))
        Data.append(value)

    print("Original Data",Data)

    Ans = ListPrime(Data)

    print("Addition of prime numbers is  : ",Ans)


if __name__ == "__main__":
    main()