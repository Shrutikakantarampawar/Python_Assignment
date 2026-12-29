FindMinimum = lambda A,B : A if A < B else B

def ReduceX(Task,Elements):

    Result = Elements[0]
    for no in Elements :
        Result = Task(Result, no)
    
      
    return Result 
            


def main():
    Data = []
    size = int(input("Enter size of elements you want to insert : "))
    for i in range(1,size + 1):
        value = int(input("Enter element : "))
        Data.append(value)
    print("List of elements : ",Data)
    RData = ReduceX(FindMinimum,Data)
    print("Minimum number is : ",RData)

if __name__ == "__main__":
    main()

