def check_prime(number):

    if number < 2:
        return False
    
    for i in range(2,int(number ** 0.5) + 1 ) :
        if number % i == 0 :
            return False

    return True
            
        
    

def main():
    value = int(input("Enter number : "))
    result = check_prime(value)
    if result :
        print("Prime number")
    else :
        print("Not Prime")

    
if __name__ == "__main__":
    main()
