import numpy as np

def calculate(list):
    # convert list into 3x3 Numpy array
    if len(list) != 9:
        raise ValueError("List must contain nine numbers.")
    
    matrix = np.array(list).reshape(3, 3)
    print(matrix)

    calculations = dict()
    # Transpose matrix to iterate over columns (which become rows)
    for col in matrix.T:
        print("Col:")
        print(col)
    for row in matrix:
        print("Row:")
        print(row)

    """
    [[0 1 2]
    [3 4 5]
    [6 7 8]]
    """
    
    return calculations