Check_Square = lambda no : no ** 2

def main():
    value = int(input("Enter a number : "))
    result = Check_Square(value)
    print("Square of number is : ",result)

if __name__ == "__main__" :
    main()