def printpattern(number):
    for i in range(number,0,-1):
        for j in range(1,i + 1):
                print(" * ",end="")
        
        print()


def main():
    size = int(input("How many lines you want to print of * : "))
    printpattern(size)

main()
