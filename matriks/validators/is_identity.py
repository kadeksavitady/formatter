# matriks/validators/is_identity.py
from ..matrix import Matrix

def is_identity(matrix: Matrix) -> bool:
    """
    Fungsi ini memeriksa apakah sebuah matriks adalah matriks identitas.
    Matriks identitas adalah matriks persegi di mana semua elemen pada 
    diagonal utama adalah 1 dan elemen lainnya adalah 0.
    """
    # 1. Periksa apakah matriks adalah matriks persegi
    if matrix.rows != matrix.cols:
        return False

    # 2. Periksa elemen-elemen matriks
    for i in range(matrix.rows):
        for j in range(matrix.cols):
            # Periksa elemen diagonal (harus 1)
            if i == j:
                if matrix.data[i][j] != 1:
                    return False
            # Periksa elemen non-diagonal (harus 0)
            else:
                if matrix.data[i][j] != 0:
                    return False
    
    # 3. Jika semua elemen sesuai, matriks adalah identitas
    return True
