FindSquare = lambda A : A ** 2 

def main() :
    Data = []
    size = int(input("How many numbers do you want to enter? "))
    for i in range(1,size + 1) :
        value = int(input("Enter number : "))
        Data.append(value)
    print("List of numbers : ",Data)
    Result = []
    Result = list(map(FindSquare,Data))
    print("Squares of numbers : ",Result)

if __name__ == "__main__" :
    main()