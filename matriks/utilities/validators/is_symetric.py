from .is_square import is_square

def is_symmetric(matrix):
    """
    Fungsi ini memeriksa apakah sebuah matriks simetris, yaitu matriks persegi 
    yang sama dengan transposenya.
    """
    if not is_square(matrix):
        return False
    
    n = len(matrix)
    for i in range(n):
        for j in range(i, n):
            if matrix[i][j] != matrix[j][i]:
                return False
                
    return True
