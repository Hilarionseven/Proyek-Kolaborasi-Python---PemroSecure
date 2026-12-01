import tkinter as tk
from kalkulator import hitung

# Membuat jendela
root = tk.Tk()
root.title("Kalkulator Python")
root.geometry("300x350")
root.resizable(False, False)

# Input angka pertama
tk.Label(root, text="Angka Pertama").pack()
angka1 = tk.Entry(root)
angka1.pack()

# Input operator
tk.Label(root, text="Operator (+ - * /)").pack()
operator = tk.Entry(root)
operator.pack()

# Input angka kedua
tk.Label(root, text="Angka Kedua").pack()
angka2 = tk.Entry(root)
angka2.pack()

# Label hasil
hasil = tk.Label(root, text="Hasil: ")
hasil.pack(pady=15)

# Fungsi tombol hitung
def proses_hitung():
    try:
        a = float(angka1.get())
        op = operator.get()
        b = float(angka2.get())

        hasil_hitung = hitung(a, op, b)
        hasil.config(text=f"Hasil: {hasil_hitung}")

    except ValueError:
        hasil.config(text="Input angka tidak valid")

# Tombol hitung
tombol = tk.Button(
    root,
    text="HITUNG",
    command=proses_hitung
)
tombol.pack()

# Menjalankan program
root.mainloop()
