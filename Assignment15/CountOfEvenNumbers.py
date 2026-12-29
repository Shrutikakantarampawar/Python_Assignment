CalculateCount = lambda A : (A % 2 == 0)

def main():
    Data = []

    size = int(input("How many elements You Want to Enter : "))
    for i in range(1,size + 1):
        value = int(input("Enter elements : "))
        Data.append(value)

    print("List of elements : ",Data)

    FData = list(filter(CalculateCount,Data))
    print("Count of even numbers from list is : ",len(FData))

if __name__ == "__main__":
    main()

