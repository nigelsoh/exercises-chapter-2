from math import isqrt

def isprime(x):
    if x < 2:
        return False

    for i in range(2, isqrt(x)+1):
        if x % i == 0:
            return False

    return True
