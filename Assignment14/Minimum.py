Check_Minimum = lambda A,B : A > B

def main():
    value1 = int(input("Enter First number : "))
    value2 = int(input("Enter Second number : "))
    result = Check_Minimum(value1,value2)
    if result :
        print("Minimum number is : ",value2)
    else :
        print("Minimum Number is  : ",value1)

if __name__ == "__main__" :
    main()