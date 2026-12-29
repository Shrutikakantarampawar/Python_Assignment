def Calculate_Addition(number):
   
    total = 0
    for i in range(1,int(number ** 0.5) + 1 ) :
        if number % i == 0:
            total = total + i
            print("factor is : ",i)
                            
            if(i != int(number / i)):
                print("factor is : ",int(number / i))
                total = total + int(number / i)

 
    return total


def main():
    value = int(input("Enter number : "))
    result = Calculate_Addition(value)
    print("Addition of all factors is : ",result)

if __name__ == "__main__":
    main()
