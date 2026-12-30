from functools import reduce

def calculate_maximum(A,B) :
    return A if A > B else B


def main():
    Data = []
    size = int(input("Enter size of list : "))
    for i in range(1,size+1):
        value = int(input("Enter element : ")) 
        Data.append(value)

    print("list : ",Data)

    result = reduce(calculate_maximum,Data)
    print('Maximum number is : ',result)

if __name__ == "__main__":
    main()