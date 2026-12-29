def chkDivisibility(no):
    return no % 5 == 0

value = int(input("Enter number : "))
result = chkDivisibility(value)
print("Divisible by 5 : ",result)