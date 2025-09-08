# matriks/validators/is_symmetric.py
from ..matrix import Matrix

def is_symmetric(matrix: Matrix) -> bool:
    """
    Fungsi ini memeriksa apakah sebuah matriks simetris, yaitu matriks persegi 
    yang sama dengan transposenya.
    """
    # 1. Periksa apakah matriks adalah matriks persegi
    if matrix.rows != matrix.cols:
        return False
    
    # 2. Periksa apakah elemen (i, j) sama dengan elemen (j, i)
    #    untuk setiap baris dan kolom.
    for i in range(matrix.rows):
        for j in range(i, matrix.cols):  # Perulangan dimulai dari i untuk efisiensi
            if matrix.data[i][j] != matrix.data[j][i]:
                return False
                
    # 3. Jika semua elemen sesuai, matriks adalah simetris
    return True
