# Komputasi Paralel Project

Program ini menghitung dan menampilkan **20 kata yang paling sering muncul** dalam sebuah file teks (`data.txt`).
Perhitungan dilakukan secara **serial** dan **paralel** menggunakan **multiprocessing**, lalu dibandingkan waktu eksekusinya.

## Cara Menjalankan

1. Instal dependensi:

   ```bash
   pip install prettytable
   ```
2. Pastikan file `data.txt` sudah tersedia di direktori yang sama dengan file program. Download contoh data: [data.txt](https://drive.google.com/file/d/1kIzDoTLKg91aStCC6hn2YSlz3ISf0twN/view?usp=drive_link)
3. Jalankan program:

   ```bash
   python main.py
   ```
4. Program akan menampilkan:

   * Ukuran file dan chunk
   * Hasil penghitungan serial dan paralel
   * Tabel 20 kata paling sering muncul
   * Ringkasan waktu eksekusi

## Output
![alt text](image.png)

## Catatan

* Program menggunakan pembacaan **chunk file 5 MB** agar efisien untuk file besar.
* Mode **paralel** memanfaatkan semua core CPU yang tersedia untuk mempercepat proses.
* Hasil akhir menampilkan perbandingan antara mode serial dan paralel dalam bentuk tabel.
