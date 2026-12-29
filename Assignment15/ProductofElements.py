from functools import reduce 

CalculateProduct = lambda A,B : A * B


def main():
    Data = []
    size = int(input("Enter size of elements you want to insert : "))
    for i in range(1,size + 1):
        value = int(input("Enter element : "))
        Data.append(value)
    print("List of elements : ",Data)
    RData = reduce(CalculateProduct,Data)
    print("Product of all elements in list is : ",RData)

if __name__ == "__main__":
    main()

