import numpy as np

def calculate(list):
    # convert list into 3x3 Numpy array
    if len(list) != 9:
        raise ValueError("List must contain nine numbers.")
    
    matrix = np.array(list).reshape(3, 3)
    print(matrix)

    calculations = {
        'mean': [],
        'variance': [],
        'standard deviation': [],
        'max': [],
        'min': [],
        'sum': []
    }
    # Transpose matrix to iterate over columns (which become rows)
    for col in matrix.T:
        print("Col:")
        print(col)
        a1_mean = col.mean
        a1_var = col.var
        a1_std = col.std
        a1_max = 
    for row in matrix:
        print("Row:")
        print(row)

    """
    [[0 1 2]
    [3 4 5]
    [6 7 8]]
    """
    
    return calculations