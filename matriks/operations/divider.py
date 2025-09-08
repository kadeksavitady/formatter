# matriks/operations/divider.py
from ..matrix import Matrix

def divide_matrices(matrix1, matrix2):
    """
    Fungsi pembagian matriks yang tidak melakukan validasi dimensi.
    Ini adalah contoh kode yang akan diperbaiki nanti.
    """
    result_data = [[matrix1.data[i][j] / matrix2.data[i][j]
                    for j in range(matrix1.cols)] for i in range(matrix1.rows)]
    return Matrix(result_data)
