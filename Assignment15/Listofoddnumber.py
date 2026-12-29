CheckOdd = lambda A : A % 2 == 1


def FilterX(Task,Elements):
    Result = []
    for no in Elements :
        ret = Task(no)
        if ret :
            Result.append(no)

    return Result 

def main():
    Data = []
    size = int(input("Enter size of elements you want to insert : "))
    for i in range(1,size + 1):
        value = int(input("Enter element : "))
        Data.append(value)
    print("List of elements : ",Data)
    FData = FilterX(CheckOdd,Data)
    print("Odd numbers list : ",FData)

if __name__ == "__main__":
    main()

