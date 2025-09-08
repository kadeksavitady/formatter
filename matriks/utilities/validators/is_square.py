# utilities/validators/is_square.py
def is_square(matrix):
    """Memeriksa apakah matriks adalah matriks persegi."""
    if not matrix:
        return False
    return len(matrix) == len(matrix[0])
