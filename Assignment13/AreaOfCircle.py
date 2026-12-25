def calculate_area(radius) :
    pi = 3.14
    return (pi * radius * radius)

def main():
    value = int(input("Enter radius : "))
  
    result = calculate_area(value)

    print("Area of circle is : ",result)

if __name__ == "__main__":
    main()