Check_Even = lambda no : (no%2 == 1)

def main():
    value = int(input("Enter a number : "))
    result = Check_Even(value)
    if result:
        print("Number is Odd")
    else :
        print("Number id Even")

if __name__ == "__main__" :
    main()