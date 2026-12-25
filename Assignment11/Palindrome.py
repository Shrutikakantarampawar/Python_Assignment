def check_palindrome(number):
    temp = number
    reverse = 0
    while temp > 0:
        reverse = (10 * reverse) +(temp % 10)
        temp = int(temp / 10)

    return number == reverse 
        
    

def main():
    value = int(input("Enter a number : "))
    result = check_palindrome(value)
    if result :
        print("Palindrome number")
    else :
        print("Not palindrome")

if __name__ == "__main__":
    main()
    