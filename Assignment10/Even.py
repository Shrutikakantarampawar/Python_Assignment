def check_even(number):
    for i in range(1,number+1):
        if (i%2 == 0):
            print(i)

def main():
    value = int(input("Enter a Number : "))
    check_even(value)
    

if __name__ == "__main__":
    main()
