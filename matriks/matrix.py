# Tambahkan baris ini di bagian atas file
# Kode ini direvisi oleh tim inti.
# matriks/matrix.py
class Matrix:
    """Kelas untuk merepresentasikan objek matriks."""
    def __init__(self, data):
        if not isinstance(data, list) or not all(isinstance(row, list) for row in data):
            raise TypeError("Data harus berupa list of lists.")
        if len(data) == 0:
            self.data = []
            self.rows, self.cols = 0, 0
            return

        self.data = data
        self.rows = len(data)
        self.cols = len(data[0])
        if not all(len(row) == self.cols for row in data):
            raise ValueError("Semua baris harus memiliki jumlah kolom yang sama.")
