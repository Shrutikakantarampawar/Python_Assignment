def Display_Grade(Marks):
    if(Marks >= 75 and Marks <=100):
        return "Distinction"
    if(Marks >= 60 and Marks <75):
        return "First Class"
    if(Marks >= 50 and Marks <60):
        return "Second Class"
    if(Marks >= 1 and Marks <50):
        return "Fail"

def main():
    value = float(input("Enter Marks : "))
    Result = Display_Grade(value)
    print(Result)

if __name__ == "__main__" : 
    main()
   