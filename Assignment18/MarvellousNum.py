def ChkPrime(number):
    if number < 2 :
        return False

    if number > 1 :
        for i in range(2,int(number ** 0.5) + 1):
            if number % i == 0 :
                return False

    return True
