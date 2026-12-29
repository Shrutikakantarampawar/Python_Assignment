def chknumber(number):
    if number > 0 :
        return "Positive number"
    
    if number < 0 :
        return "Negative number"
    
    else :
        return "Zero"

def main():
    no = int(input("Enter number : "))
    result = chknumber(no)
    print(result)

if __name__ == "__main__":
    main()