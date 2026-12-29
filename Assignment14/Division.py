Check_Even = lambda no : (no%5 == 0)

def main():
    value = int(input("Enter a number : "))
    result = Check_Even(value)
    if result:
        print("Number is divisible by 5")
    else :
        print("Number is not divisible by 5")

if __name__ == "__main__" :
    main()