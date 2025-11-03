import time, os
from collections import Counter
from multiprocessing import Pool, cpu_count
from prettytable import PrettyTable

# Parameter
FILENAME = "data.txt"
MB = 1024 * 1024
CHUNK_SIZE = 5 * MB  # 5 MB per chunk

# Fungsi
def clean_and_split(text):
    # Membersihkan dan memisahkan kata dari teks.
    return [
        w.strip('.,!?;:"()[]{}').lower()
        for w in text.split()
        if w.strip('.,!?;:"()[]{}')
    ]

def count_chunk(chunk_text):
    # Menghitung frekuensi kata pada potongan teks.
    words = clean_and_split(chunk_text)
    return Counter(words), len(words)

def merge_counters(counters):
    # Menggabungkan hasil Counter dari tiap proses.
    total = Counter()
    for c in counters:
        total.update(c)
    return total

def read_chunk_safely(f, chunk_size):
    # Membaca chunk file dengan aman agar tidak potong kata di tengah.
    chunk = f.read(chunk_size)
    if not chunk:
        return ''
    next_part = f.readline()  # pastikan chunk selesai di akhir baris
    chunk += next_part
    return chunk

# Fungsi Serial
def count_words_serial(filename):
    counter = Counter()
    total_words = 0
    with open(filename, "r", encoding="utf-8", errors="ignore") as f:
        for line in f:
            words = clean_and_split(line)
            total_words += len(words)
            counter.update(words)
    return counter, total_words

# Fungsi Paralel
def count_words_parallel(filename, num_processes=None):
    if num_processes is None:
        num_processes = min(cpu_count(), 12)

    counters = []
    total_words = 0

    with open(filename, "r", encoding="utf-8", errors="ignore") as f:
        with Pool(processes=num_processes) as pool:
            while True:
                chunk = read_chunk_safely(f, CHUNK_SIZE)
                if not chunk:
                    break
                counters.append(pool.apply_async(count_chunk, (chunk,)))

            pool.close()
            pool.join()

    merged_counter = Counter()
    for result in counters:
        c, total = result.get()
        merged_counter.update(c)
        total_words += total  # total kata dikumpulkan di sini

    return merged_counter, total_words


# Main Program
if __name__ == "__main__":
    print("--- Program Mulai ---\n")
    print(f"Memproses file  : {FILENAME}")
    print(f"Ukuran file     : {(os.path.getsize(FILENAME) / MB):.2f} MB")
    print(f"Ukuran chunk    : {CHUNK_SIZE / MB} MB\n")

    # Serial
    print("Proses Serial...")
    start = time.time()
    counter_serial, total_serial = count_words_serial(FILENAME)
    time_serial = time.time() - start

    # Paralel
    print("Proses Paralel...")
    start = time.time()
    counter_parallel, total_parallel = count_words_parallel(FILENAME)
    time_parallel = time.time() - start

    # Tabel hasil
    table = PrettyTable()
    table.field_names = ["No", "Kata (Serial)", "Jumlah (Serial)", "Kata (Paralel)", "Jumlah (Paralel)"]

    top_serial = counter_serial.most_common(20)
    top_parallel = counter_parallel.most_common(20)

    for i in range(20):
        word_s, count_s = top_serial[i] if i < len(top_serial) else ("-", 0)
        word_p, count_p = top_parallel[i] if i < len(top_parallel) else ("-", 0)
        table.add_row([i + 1, word_s, count_s, word_p, count_p])

    print("\n--- Tabel 20 Kata Paling Sering ---\n")
    print(table)

    # Kesimpulan
    print("\n--- Summary Eksekusi ---\n")
    print(f"Jumlah total kata (serial)   : {total_serial}")
    print(f"Jumlah total kata (paralel)  : {total_parallel}")
    print(f"Waktu eksekusi serial        : {time_serial:.2f} detik")
    print(f"Waktu eksekusi paralel       : {time_parallel:.2f} detik")
    print(f"Jumlah CPU digunakan         : {cpu_count()} core")
    
    print("\n--- Program Selesai ---")
