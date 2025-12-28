import numpy as np
def checkerboard(n):
    allzeros = np.zeros((n,n), dtype=int)
    for i in range(n):
        if i % 2 == 0:
            allzeros[i, 1::2] = 1
        else:
            allzeros[i, 0::2] = 1

    return allzeros           