def calculate_area(lenth,width) :
    return lenth * width

def main():
    value1 = int(input("Enter length : "))
    value2 = int(input("Enter width : "))

    result = calculate_area(value1,value2)

    print("Area of rectangle is : ",result)

if __name__ == "__main__":
    main()