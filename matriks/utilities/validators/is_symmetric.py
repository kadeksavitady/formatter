# utilities/validators/is_symmetric.py
from .is_square import is_square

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
