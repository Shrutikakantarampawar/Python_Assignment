def print_numbers(num):
    for i in range(num,0,-1) :
        print(i)
    


def main():
    value = int(input("Enter number : "))

    print_numbers(value)

    
    


if __name__ == "__main__":
    main()