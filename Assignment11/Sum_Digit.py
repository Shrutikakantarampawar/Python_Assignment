def find_sum(number):
    sum = 0
    while number > 0 :
       sum = sum + (number % 10)
       number = int(number/10)
       
    return sum



def main():
    value = int(input("Enter a number: "))
    result = find_sum(value)
    print("Sum of digits in number : ",result)

if __name__ == "__main__":
    main()