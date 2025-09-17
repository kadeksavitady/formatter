# matriks/main.py
from matriks.matrix import Matrix
from matriks.operations.adder import add_matrices
from matriks.operations.multiplier import multiply_matrices
from matriks.utilities import print_matrix
from exporters.csv_exporter import export_to_csv

if __name__ == "__main__":
    matriks_a = Matrix([[1, 2], [3, 4]])
    matriks_b = Matrix([[5, 6], [7, 8]])
    matriks_c = Matrix([[10, 20], [30, 40]])

    print("Hasil Penjumlahan:")
    print_matrix(add_matrices(matriks_a, matriks_b))

    print("\nHasil Perkalian:")
    print_matrix(multiply_matrices(matriks_a, matriks_b))

    print("\nMenyimpan Matriks C ke file CSV:")
    export_to_csv(matriks_c, "matriks_c.csv")
