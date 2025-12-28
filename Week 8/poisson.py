import math
def poisson(k, lam):
    my_eq = (math.exp(-lam) * lam ** k) / math.factorial(k)
    return my_eq