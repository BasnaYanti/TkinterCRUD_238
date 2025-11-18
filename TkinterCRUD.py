import sqlite3
import tkinter as tk
from tkinter import messagebox

# --- Bagian Database ---
def create_table():
    conn = sqlite3.connect('nilai_siswa.db')
    cursor = conn.cursor()
    # Membuat tabel sesuai permintaan soal
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS nilai_siswa (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nama_siswa TEXT,
            biologi INTEGER,
            fisika INTEGER,
            inggris INTEGER,
            prediksi_fakultas TEXT
        )
    ''')
    conn.commit()
    conn.close()

def insert_data(nama, bio, fis, ing, prediksi):
    conn = sqlite3.connect('nilai_siswa.db')
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO nilai_siswa (nama_siswa, biologi, fisika, inggris, prediksi_fakultas)
        VALUES (?, ?, ?, ?, ?)
    ''', (nama, bio, fis, ing, prediksi))
    conn.commit()
    conn.close()

# --- Bagian GUI (Class) ---
class AppNilaiSiswa(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Prediksi Fakultas Siswa")
        self.geometry("350x300")

        # Label dan Entry untuk Nama
        tk.Label(self, text="Nama Siswa:").pack(pady=5)
        self.ent_nama = tk.Entry(self)
        self.ent_nama.pack()

        # Label dan Entry untuk Nilai Biologi
        tk.Label(self, text="Nilai Biologi:").pack(pady=5)
        self.ent_biologi = tk.Entry(self)
        self.ent_biologi.pack()

        # Label dan Entry untuk Nilai Fisika
        tk.Label(self, text="Nilai Fisika:").pack(pady=5)
        self.ent_fisika = tk.Entry(self)
        self.ent_fisika.pack()

        # Label dan Entry untuk Nilai Inggris
        tk.Label(self, text="Nilai Inggris:").pack(pady=5)
        self.ent_inggris = tk.Entry(self)
        self.ent_inggris.pack()

        # Tombol Submit
        tk.Button(self, text="Submit Nilai", command=self.simpan_data).pack(pady=20)

    def simpan_data(self):
        nama = self.ent_nama.get()
        bio_str = self.ent_biologi.get()
        fis_str = self.ent_fisika.get()
        ing_str = self.ent_inggris.get()

        if not nama or not bio_str or not fis_str or not ing_str:
            messagebox.showwarning("Peringatan", "Semua data harus diisi!")
            return

        try:
            bio = int(bio_str)
            fis = int(fis_str)
            ing = int(ing_str)

            # --- Logika Prediksi Sesuai Soal ---
            if bio > fis and bio > ing:
                prediksi = "Kedokteran"
            elif fis > bio and fis > ing:
                prediksi = "Teknik"
            elif ing > bio and ing > fis:
                prediksi = "Bahasa"
            else:
                # Tambahan jika ada nilai yang sama/tidak ada yang dominan
                prediksi = "Belum dapat diprediksi" 
            
            # Simpan ke SQLite
            insert_data(nama, bio, fis, ing, prediksi)
            
            messagebox.showinfo("Sukses", f"Data berhasil disimpan!\nPrediksi: {prediksi}")
            
            # Reset form
            self.ent_nama.delete(0, tk.END)
            self.ent_biologi.delete(0, tk.END)
            self.ent_fisika.delete(0, tk.END)
            self.ent_inggris.delete(0, tk.END)

        except ValueError:
            messagebox.showerror("Error", "Nilai harus berupa angka!")

# --- Main Program ---
if __name__ == "__main__":
    create_table()  # Buat tabel dulu jika belum ada
    app = AppNilaiSiswa()
    app.mainloop()