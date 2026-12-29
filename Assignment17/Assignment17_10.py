def calculate_addition_of_digits(number):
   number = abs(number)
   digit = 0

   while number > 0:
        digit = digit + number % 10
        number = number // 10
   
   return digit

    


def main():
    no = int(input("Enter number : "))
    result = calculate_addition_of_digits(no)
    print("Additon of digits in number is : ",result)

main()
