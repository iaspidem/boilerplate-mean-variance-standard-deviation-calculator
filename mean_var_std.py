import numpy as np

def calculate(list):
    # convert list into 3x3 Numpy array
    if len(list) != 9:
        raise ValueError("List must contain nine numbers.")
    else:
        matrix = np.array(list).reshape(3, 3)
        print(matrix)

        calculations = {}

    return calculations