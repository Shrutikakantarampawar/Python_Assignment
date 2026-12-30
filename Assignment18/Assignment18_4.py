def calculate_frequency(number,elements):
    count = 0
    
    for no in elements:
        if number == no:
            count = count + 1

    return count

def main():
    size = int(input("Number of elements : "))
    Data = []
    for i in range(1,size+1):
        no = int(input("Enter number : "))
        Data.append(no)

    print("Input elements",Data)

    X = int(input("Enter element to search : "))
    result = calculate_frequency(X,Data)

    print("Count of number is : ",result)

main()