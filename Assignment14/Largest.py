largest = lambda A,B,C : (A if A > B else B) if (A if A > B else B) > C else C   
def main():
    value1 = int(input("Enter first number : "))
    value2 = int(input("Enter second number : "))
    value3 = int(input("Enter third number : "))
    result = largest(value1,value2,value3)
    print("largest number is : ",result)

if __name__ == "__main__" :
    main()