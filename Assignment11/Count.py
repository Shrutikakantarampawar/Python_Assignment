def check_count(number):
    count = 0
    if number == 0 :
        count = 1
    while number > 0 :
       number = int(number / 10)
       count = count + 1
    return count



def main():
    value = int(input("Enter a number: "))
    result = check_count(value)
    print("Count of digits in a number is : ",result)

if __name__ == "__main__":
    main()