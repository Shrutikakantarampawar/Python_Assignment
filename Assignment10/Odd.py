def check_odd(number):
    oddlist = []
    for i in range(1,number+1):
        if (i%2 != 0):
            oddlist.append(i)
    return oddlist
            

def main():
    value = int(input("Enter a Number : "))
    result = check_odd(value)
    print("Odd numbers are : ",result)
    

if __name__ == "__main__":
    main()
