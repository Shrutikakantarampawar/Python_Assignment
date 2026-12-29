Check_Cube = lambda no : no ** 3

def main():
    value = int(input("Enter a number : "))
    result = Check_Cube(value)
    print("Cube of number is : ",result)

if __name__ == "__main__" :
    main()