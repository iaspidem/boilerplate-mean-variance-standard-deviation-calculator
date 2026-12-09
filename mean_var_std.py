import numpy as np

def calculate(list):
    # convert list into Numpy array
    if len(list) != 9:
        raise ValueError("List must contain nine numbers.")
    
    matrix = np.array(list)
    # First compute stats for flattened matrix
    fl_stats = [
        matrix.mean(),
        matrix.var(),
        matrix.std(),
        matrix.max(),
        matrix.min(),
        matrix.sum()
    ]
    # reshape array into 3x3 matrix
    matrix = matrix.reshape(3, 3)
    #print(matrix)

    # initialise dict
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
    a2_mean = []
    a2_var = []
    a2_std = []
    a2_max = []
    a2_min = []
    a2_sum = []

    # Transpose matrix to iterate over columns (which become rows)
    for col in matrix.T:
        a1_mean.append(col.mean())
        a1_var.append(col.var())
        a1_std.append(col.std())
        a1_max.append(col.max())
        a1_min.append(col.min())
        a1_sum.append(col.sum())

    a1_stats = [a1_mean, a1_var, a1_std, a1_max, a1_min, a1_sum]

    # Iterate over rows
    for row in matrix:
        a2_mean.append(row.mean())
        a2_var.append(row.var())
        a2_std.append(row.std())
        a2_max.append(row.max())
        a2_min.append(row.min())
        a2_sum.append(row.sum())

    a2_stats = [a2_mean, a2_var, a2_std, a2_max, a2_min, a2_sum]

    i = 0
    for value in calculations.values():
        value.append(a1_stats[i])
        value.append(a2_stats[i])
        value.append(fl_stats[i])
        i += 1

    return calculations