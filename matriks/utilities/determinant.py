# utilities/determinant.py
def find_determinant(matrix):
    """Menghitung determinan matriks 2x2."""
    if len(matrix) != 2 or len(matrix[0]) != 2:
        raise ValueError("Hanya bisa menghitung determinan matriks 2x2.")
    return matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]
