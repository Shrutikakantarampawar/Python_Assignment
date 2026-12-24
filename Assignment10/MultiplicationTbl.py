def MultiplicationTable(No1) :
    for i in range(1,11):
        print(No1 * i)

def main():
    Value1 = int(input("Enetr a Number : "))
    MultiplicationTable(Value1)
  

if __name__ == "__main__":
    main()