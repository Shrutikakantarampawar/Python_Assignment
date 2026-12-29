def count_digit(number):
    temp = str(number)
    length = len(temp)
    return length


def main():
    no = int(input("Enter number : "))
    result = count_digit(no)
    print("Count of digits in number is : ",result)

main()
