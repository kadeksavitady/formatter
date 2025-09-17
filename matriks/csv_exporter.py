import csv

def export_to_csv(matrix, filename="matrix.csv"):
    """Ekspor matriks ke file CSV"""
    with open(filename, mode="w", newline="") as file:
        writer = csv.writer(file)
        writer.writerows(matrix)
    print(f"Matriks berhasil diekspor ke {filename}")

