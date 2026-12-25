def check_perfect(num):
    x = []
    sum = 0
    for i in range(1,num):
        if(num%i == 0):
            sum = sum + i

    return sum == num

def main():
    value = int(input("Enter a number : "))
    result = check_perfect(value)
    if result:
        print("Perfect number")
    else:
        print("not perfect")

if __name__ == "__main__":
    main()