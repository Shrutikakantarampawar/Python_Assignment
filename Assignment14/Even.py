Check_Even = lambda no : (no%2 == 0)

def main():
    value = int(input("Enter a number : "))
    result = Check_Even(value)
    if result:
        print("Number is Even")
    else :
        print("Number id odd")

if __name__ == "__main__" :
    main()