GetStrings = lambda A : (len(A) > 5)


def FilterX(Task,Elements):
    Result = []
    for no in Elements :
        ret = Task(no)
        if ret :
            Result.append(no)

    return Result 

def main():
    Data = []
    size = int(input("How many Strings You Want to Enter : "))
    for i in range(1,size + 1):
        value = input("Enter String : ")
        Data.append(value)
    print("List of Strings : ",Data)
    FData = FilterX(GetStrings,Data)
    print("Stings greater than length 5 : ",FData)

if __name__ == "__main__":
    main()

