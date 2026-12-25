def reverse_number(number):
    reverse = 0
    while number > 0 :
       reverse = (10 * reverse) + (number%10)
       number = int(number/10)
       
    return reverse



def main():
    value = int(input("Enter a number: "))
    result = reverse_number(value)
    print("Reverse number : ",result)

if __name__ == "__main__":
    main()