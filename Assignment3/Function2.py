def Display():
    print("Inside Display")

def main():
    Result = Display()
    print(Result)
    print(type(Result))

if __name__ == "__main__" :
    main()


    # This function does not return anything so default return type of this function is NoneType