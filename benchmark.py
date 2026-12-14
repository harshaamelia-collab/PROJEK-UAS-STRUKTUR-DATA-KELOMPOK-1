"""Pengukuran waktu eksekusi insert, search, dan delete pada berbagai ukuran data.

Jalankan:  python benchmark.py
Hasil adalah waktu total (detik) untuk menjalankan operasi tersebut; search dan
delete dilakukan pada K key yang sama untuk semua struktur data.

Penanggung jawab: Fadhel
"""

import random
import time

from bst import BST
from dynamic_array import DynamicArray
from hash_table import HashTable
from linked_list import LinkedList

UKURAN = [100, 1000, 10000]
K = 100  # jumlah operasi search/delete per pengukuran


def ukur(fungsi):
    mulai = time.perf_counter()
    fungsi()
    return time.perf_counter() - mulai


def benchmark_ukuran(n, seed=1):
    rnd = random.Random(seed)
    keys = [f"B{i:05d}" for i in range(1, n + 1)]
    rnd.shuffle(keys)
    sampel = rnd.sample(keys, min(K, n))
    hasil = {}

    # --- Array dinamis ---
    arr = DynamicArray()
    t_ins = ukur(lambda: [arr.tambah(k) for k in keys])
    t_cari = ukur(lambda: [arr.cari_indeks(lambda x, s=s: x == s) for s in sampel])
    t_hapus = ukur(lambda: [arr.hapus(arr.cari_indeks(lambda x, s=s: x == s)) for s in sampel])
    hasil["Array dinamis"] = (t_ins, t_cari, t_hapus)

    # --- Linked list ---
    ll = LinkedList()
    t_ins = ukur(lambda: [ll.insert_akhir(k) for k in keys])
    t_cari = ukur(lambda: [ll.cari(lambda x, s=s: x == s) for s in sampel])
    t_hapus = ukur(lambda: [ll.hapus(lambda x, s=s: x == s) for s in sampel])
    hasil["Linked list"] = (t_ins, t_cari, t_hapus)

    # --- BST (data acak) ---
    bst = BST()
    t_ins = ukur(lambda: [bst.insert(k, k) for k in keys])
    t_cari = ukur(lambda: [bst.cari(s) for s in sampel])
    t_hapus = ukur(lambda: [bst.hapus(s) for s in sampel])
    hasil["BST"] = (t_ins, t_cari, t_hapus)

    # --- Hash table ---
    ht = HashTable()
    t_ins = ukur(lambda: [ht.insert(k, k) for k in keys])
    t_cari = ukur(lambda: [ht.cari(s) for s in sampel])
    t_hapus = ukur(lambda: [ht.hapus(s) for s in sampel])
    hasil["Hash table"] = (t_ins, t_cari, t_hapus)
    return hasil


def jalankan():
    semua = {n: benchmark_ukuran(n) for n in UKURAN}
    operasi = ["Insert (semua data)", f"Search ({K} key)", f"Delete ({K} key)"]
    print("Waktu eksekusi (detik)")
    for idx, nama_op in enumerate(operasi):
        print(f"\n{nama_op}")
        print(f"{'Struktur data':<16}" + "".join(f"{n:>14}" for n in UKURAN))
        for struktur in ["Array dinamis", "Linked list", "BST", "Hash table"]:
            baris = f"{struktur:<16}"
            for n in UKURAN:
                baris += f"{semua[n][struktur][idx]:>14.6f}"
            print(baris)
    return semua


if __name__ == "__main__":
    jalankan()
