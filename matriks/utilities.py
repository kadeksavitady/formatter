# matriks/utilities.py
def print_matrix(matrix):
    for row in matrix.data:
        print(row)


# utilities.py
import math

def find_determinant(matrix):
    """Menghitung determinan matriks 2x2."""
    if len(matrix) != 2 or len(matrix[0]) != 2:
        raise ValueError("Hanya bisa menghitung determinan matriks 2x2.")
    return matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]

def is_square(matrix):
    """Memeriksa apakah matriks adalah matriks persegi."""
    if not matrix:
        return False
    return len(matrix) == len(matrix[0])

def is_symmetric(matrix):
    """Memeriksa apakah matriks simetris."""
    if not is_square(matrix):
        return False
    n = len(matrix)
    for i in range(n):
        for j in range(i + 1, n):
            if matrix[i][j] != matrix[j][i]:
                return False
    return True

def get_matrix_size(matrix):
    """Mendapatkan ukuran matriks."""
    if not matrix:
        return (0, 0)
    return (len(matrix), len(matrix[0]))
