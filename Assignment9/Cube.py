def FindCube(No1):
    return (No1 ** 3)

def main():
    Value1 = int(input("Enetr A number : "))
    Result = FindCube(Value1)
    print("Cube is :",Result)

if __name__ == "__main__":
    main()
