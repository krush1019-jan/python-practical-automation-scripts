def get_matrix_element(matrix, row, column):
    try:
        return matrix[row][column]

    except TypeError:
        return None

    except IndexError:
        return 0


matrix = [
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
]

print(get_matrix_element(matrix, 1, 1))
print(get_matrix_element(matrix, "1", 1))
print(get_matrix_element(matrix, 5, 1))