# PROJEK-UAS-STRUKTUR-DATA-KELOMPOK-1
SISTEM MANAJEMEN PERPUSTAKAAN DIGITAL

Project UAS Struktur Data (PIF251315) — Program Studi Teknik Informatika, Fakultas Sains dan Teknologi, UIN Sultan Syarif Kasim Riau, Tahun Akademik 2025/2026.

Sistem Manajemen Perpustakaan Digital (Kelompok 1)

Identitas Kelompok

| Komponen | Isian |
|---|---|
| Nomor Kelompok | 1 (Satu)|
| Anggota | Harshanda Milani Amaliyah — [12550122162] |
| Anggota | Mhd Daffie Al Kadri — [12550112126] |
| Anggota | Fadhel Budhianto — [12550112172] |
| Repository GitHub | [https://github.com/harshaamelia-collab/PROJEK-UAS-STRUKTUR-DATA-KELOMPOK-1.git] |

> Lengkapi nama lengkap, NIM, nama kelompok, ketua, dan tautan GitHub sebelum pengumpulan.

Deskripsi Aplikasi

Aplikasi mengelola koleksi buku, data anggota, peminjaman dan pengembalian, antrean peminjaman, riwayat transaksi, pembatalan aksi terakhir, serta keterhubungan lokasi rak. Program menyediakan CLI dan GUI desktop Tkinter. Keduanya mempertahankan susunan tujuh menu utama: Dashboard, Data Buku, Anggota, Transaksi, Riwayat & Undo, Lokasi Rak, dan Uji Kinerja.

Seluruh data demonstrasi merupakan data simulasi. Data disimpan di memori selama aplikasi berjalan; belum menggunakan database permanen.

Pemetaan Struktur Data

| Struktur data | Implementasi | Pemanfaatan |
|---|---|---|
| Array dinamis | `dynamic_array.py` | Koleksi buku, anggota, dan daftar rak |
| Linked List | `linked_list.py` | Riwayat transaksi serta chaining pada bucket Hash Table |
| Stack | `stack.py` | Riwayat aksi untuk fitur Undo; juga dipakai traversal DFS/BST helper |
| Queue | `queue_ds.py` | Antrean peminjaman FIFO dan traversal BFS |
| BST | `bst.py` | Pencarian buku berdasarkan ID Buku; insert, search, delete, preorder, inorder, postorder |
| Hash Table | `hash_table.py` | Pencarian anggota berdasarkan ID Anggota; chaining, collision, load factor, resizing |
| Graph | `graph.py` | Hubungan rak dengan adjacency list; BFS dan DFS |

Fitur GUI

- Dashboard informatif: ringkasan koleksi, anggota, buku dipinjam, jumlah transaksi terlambat, serta pilihan buku lengkap dengan ilustrasi cover, penulis, kategori, tahun, dan sinopsis.
- Katalog buku: pencarian, filter kategori, tambah, edit, hapus, dan pratinjau sampul ilustratif.
- Transaksi: pinjam/kembali, antrean FIFO, masa pinjam 14 hari, tabel pemantauan dengan kolom terlambat, dan denda otomatis Rp1.000 per hari. Tanggal pinjam dapat diisi tanggal lampau untuk simulasi reminder/denda.
- Riwayat & Undo: daftar transaksi beserta jatuh tempo dan estimasi denda; pembatalan aksi terakhir memakai Stack.
- Lokasi rak: peta node interaktif; klik rak untuk melihat koleksi pada rak tersebut, serta traversal BFS/DFS dan adjacency list.
- Uji kinerja: pengukuran insert, search, dan delete pada 100, 1.000, dan 10.000 record.

> Denda hanya simulasi akademik, bukan tagihan atau pembayaran sungguhan. Pratinjau sampul dibuat secara lokal sebagai ilustrasi katalog; aplikasi tidak mengunduh cover penerbit.

Ringkasan Kompleksitas

| Struktur | Insert | Search | Delete | Catatan |
|---|---:|---:|---:|---|
| Array dinamis | O(1) amortized | O(n) | O(n) | Akses indeks O(1); resize sesekali O(n) |
| Linked List | O(1) di tail | O(n) | O(n) | Penghapusan perlu mencari node sebelumnya |
| Stack | O(1) amortized push | — | O(1) pop | LIFO |
| Queue | O(1) enqueue | — | O(1) dequeue | FIFO |
| BST | O(log n) average, O(n) worst | O(log n) average, O(n) worst | O(log n) average, O(n) worst | Bergantung bentuk tree |
| Hash Table | O(1) average, O(n) worst | O(1) average, O(n) worst | O(1) average, O(n) worst | Chaining; resize dapat memerlukan rehash O(n) |
| Graph adjacency list | O(1) rata-rata tambah simpul* | BFS/DFS O(V+E) | — | BFS/DFS memakai Queue/Stack dan HashTable |

Kompleksitas tambah simpul bergantung operasi hash dan penyimpanan adjacency list.

Struktur Folder

```text
perpustakaan_digital/
├── main.py                 # aplikasi CLI
├── gui.py                  # aplikasi GUI Tkinter
├── models.py               # kelas Buku, Anggota, Transaksi, Rak
├── perpustakaan.py         # integrasi fitur dan struktur data
├── dynamic_array.py        # Array dinamis buatan sendiri
├── linked_list.py          # Linked List buatan sendiri
├── stack.py                # Stack LIFO
├── queue_ds.py             # Queue FIFO
├── bst.py                  # Binary Search Tree
├── hash_table.py           # Hash Table dengan chaining
├── graph.py                # Graph adjacency list, BFS, DFS
├── data_simulasi.py        # generator data simulasi
├── benchmark.py            # pengukuran waktu operasi
└── test_struktur_data.py   # pengujian otomatis
```

Kebutuhan

- Python 3.8 atau lebih baru (disarankan Python 3.10+).
- Tkinter untuk menjalankan GUI (umumnya tersedia pada instalasi Python desktop).
- Tidak memerlukan paket pihak ketiga untuk menjalankan aplikasi.
- `pytest` opsional untuk menjalankan tes dengan test runner; skrip tes juga dapat dijalankan langsung tanpa pytest.

Cara Menjalankan

Jalankan perintah dari folder `perpustakaan_digital`.

```bash
# Aplikasi CLI (antarmuka minimum sesuai ketentuan dosen)
python main.py

# Aplikasi GUI modern bertema natural green & ivory
python gui.py

# Data simulasi dimuat otomatis saat aplikasi dimulai

# Pengujian otomatis tanpa instalasi tambahan
python test_struktur_data.py

# Atau jika pytest tersedia
pytest -q

# Benchmark 100, 1.000, dan 10.000 data
python benchmark.py
```

Catatan Implementasi dan Batasan

- BST menggunakan ID Buku sebagai key. Kinerja BST bergantung pada bentuk tree; rata-rata dapat mendekati O(log n), sedangkan kasus terburuk O(n) ketika skewed.
- Hash Table menggunakan fungsi hash polinomial basis 31 dan collision handling dengan chaining (Linked List). Kapasitas bertambah dua kali lipat saat load factor melewati ambang 0,75.
- Graph utama adalah graph tidak berarah dan berbobot; bobot merepresentasikan jarak antar-rak dalam meter. BFS dan DFS digunakan untuk menelusuri keterhubungan, bukan menghitung rute terpendek berbobot.
- Data bersifat simulasi dan hanya berada di memori; perubahan akan hilang ketika program ditutup atau data direset.
- GUI menyediakan tampilan tambahan. Demonstrasi akademik struktur data tetap dapat dilakukan melalui menu CLI.

Status Pengujian

Pengujian mencakup Array dinamis, Linked List, Stack, Queue, BST, Hash Table, Graph, integrasi transaksi, snapshot antrean, variasi Graph, perhitungan jatuh tempo/denda, statistik dashboard, dan pengembalian buku. Jalankan `python test_struktur_data.py` atau `pytest -q` untuk mengulang pengujian pada komputer penguji.
