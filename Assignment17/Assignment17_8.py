def printnumberpattern(number):
    for i in range(1,number + 1):
        for j in range(1,i+1):
            print(j,end=" ")
                
        
        print()


def main():
    size = int(input("How many lines you want to print of * : "))
    printnumberpattern(size)

main()
