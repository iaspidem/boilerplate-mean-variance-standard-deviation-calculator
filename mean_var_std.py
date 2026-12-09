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
    a1_mean = []
    a1_var = []
    a1_std = []
    a1_max = []
    a1_min = []
    a1_sum = []
    # Transpose matrix to iterate over columns (which become rows)
    for col in matrix.T:
        #print("Col:")
        #print(col)
        a1_mean.append(col.mean())
        a1_var.append(col.var())
        a1_std.append(col.std())
        a1_max.append(col.max())
        a1_min.append(col.min())
        a1_sum.append(col.sum())

    a1_stats = [a1_mean, a1_var, a1_std, a1_max, a1_min, a1_sum]
    for stat in a1_stats:
        print("Stat")
        print(stat)
    i = 0
    for value in calculations.values():
        value.append(a1_stats[i])
        #print(value)
        i += 1

    for row in matrix:
        print("Row:")
        print(row)

    """
    [[0 1 2]
    [3 4 5]
    [6 7 8]]
    """
    
    return calculations