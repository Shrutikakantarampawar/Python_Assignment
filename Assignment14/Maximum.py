Check_Maximum = lambda A,B : A > B

def main():
    value1 = int(input("Enter First number : "))
    value2 = int(input("Enter Second number : "))
    result = Check_Maximum(value1,value2)
    if result :
        print("Maximum number is : ",value1)
    else :
        print("Maximum Number is  : ",value2)

if __name__ == "__main__" :
    main()