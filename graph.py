"""Graph dengan adjacency list, BFS, dan DFS.

Graph utama perpustakaan: tidak berarah dan berbobot (bobot = jarak antar rak
dalam meter). BFS/DFS tidak memakai bobot. Parameter `berarah` dan `berbobot`
memungkinkan variasi graph untuk demonstrasi.

Adjacency list: HashTable (simpul -> LinkedList berisi [tetangga, bobot]).
Daftar simpul menurut urutan masuk disimpan di DynamicArray.

Penanggung jawab: Daffie
"""

from dynamic_array import DynamicArray
from hash_table import HashTable
from linked_list import LinkedList
from queue_ds import Queue
from stack import Stack


class Graph:
    def __init__(self, berarah=False, berbobot=True):
        self.berarah = berarah
        self.berbobot = berbobot
        self._simpul = DynamicArray()
        self._adj = HashTable()

    def jenis(self):
        arah = "berarah" if self.berarah else "tidak berarah"
        bobot = "berbobot" if self.berbobot else "tidak berbobot"
        return f"{arah}, {bobot}"

    def ada_simpul(self, simpul):
        return self._adj.cari(simpul) is not None

    def tambah_simpul(self, simpul):
        if self.ada_simpul(simpul):
            return False
        self._simpul.tambah(simpul)
        self._adj.insert(simpul, LinkedList())
        return True

    def tambah_sisi(self, asal, tujuan, bobot=1):
        if not self.ada_simpul(asal) or not self.ada_simpul(tujuan):
            return False
        if not self.berbobot:
            bobot = 1
        self._adj.cari(asal).insert_akhir([tujuan, bobot])
        if not self.berarah:
            self._adj.cari(tujuan).insert_akhir([asal, bobot])
        return True

    def tetangga(self, simpul):
        daftar = self._adj.cari(simpul)
        return daftar if daftar is not None else LinkedList()

    def bfs(self, awal):
        """Breadth-first search memakai Queue. O(V + E)."""
        if not self.ada_simpul(awal):
            return None
        dikunjungi = HashTable()
        antrean = Queue()
        hasil = []
        dikunjungi.insert(awal, True)
        antrean.enqueue(awal)
        while not antrean.kosong():
            sekarang = antrean.dequeue()
            hasil.append(sekarang)
            for tujuan, _ in self.tetangga(sekarang):
                if dikunjungi.cari(tujuan) is None:
                    dikunjungi.insert(tujuan, True)
                    antrean.enqueue(tujuan)
        return hasil

    def dfs(self, awal):
        """Depth-first search memakai Stack (iteratif). O(V + E)."""
        if not self.ada_simpul(awal):
            return None
        dikunjungi = HashTable()
        tumpukan = Stack()
        hasil = []
        tumpukan.push(awal)
        while not tumpukan.kosong():
            sekarang = tumpukan.pop()
            if dikunjungi.cari(sekarang) is not None:
                continue
            dikunjungi.insert(sekarang, True)
            hasil.append(sekarang)
            # masukkan tetangga dalam urutan terbalik agar tetangga pertama diproses dulu
            tetangga_list = [t for t, _ in self.tetangga(sekarang)]
            for i in range(len(tetangga_list) - 1, -1, -1):
                if dikunjungi.cari(tetangga_list[i]) is None:
                    tumpukan.push(tetangga_list[i])
        return hasil

    def tampilkan(self):
        print(f"Jenis graph: {self.jenis()}")
        for simpul in self._simpul:
            parts = []
            for tujuan, bobot in self.tetangga(simpul):
                parts.append(f"{tujuan}({bobot})" if self.berbobot else tujuan)
            print(f"  {simpul} -> {', '.join(parts) if parts else '-'}")

    def daftar_simpul(self):
        return list(self._simpul)


def contoh_variasi_graph():
    """Demonstrasi empat variasi graph pada konfigurasi simpul yang sama."""
    konfigurasi = [
        (False, False, "Tidak berarah, tidak berbobot"),
        (False, True, "Tidak berarah, berbobot (jarak rak, graph utama)"),
        (True, False, "Berarah, tidak berbobot"),
        (True, True, "Berarah, berbobot"),
    ]
    for berarah, berbobot, judul in konfigurasi:
        g = Graph(berarah=berarah, berbobot=berbobot)
        for s in ("R01", "R02", "R03"):
            g.tambah_simpul(s)
        g.tambah_sisi("R01", "R02", 5)
        g.tambah_sisi("R02", "R03", 8)
        print(f"\n== {judul} ==")
        g.tampilkan()
        print(f"  BFS dari R01: {g.bfs('R01')}")
