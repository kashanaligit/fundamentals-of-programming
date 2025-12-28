def isprime(integer):
    if integer <= 1:
        return False
    for j in range(2, int(integer**0.5) + 1):
        if integer % j == 0:
            return False
    return True

print(isprime(2))    
    
