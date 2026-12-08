import numpy as np

def calculate(list):
    # convert list into 3x3 Numpy array
    matrix = np.array(list).reshape(3, 3)
    print(matrix)

    return calculations