"""Hash Table buatan sendiri dengan collision handling chaining.

- Fungsi hash: polinomial (basis 31) atas karakter key, lalu modulo kapasitas.
- Collision: chaining memakai linked list pada tiap bucket.
- Resize: kapasitas digandakan saat load factor (n/m) melebihi batas (default 0,75).

Dipakai untuk pencarian anggota berdasarkan ID Anggota.

Penanggung jawab: Fadhel
"""

from linked_list import LinkedList


class HashTable:
    def __init__(self, kapasitas=11, batas_load_factor=0.75, tampilkan_resize=False):
        self.tampilkan_resize = tampilkan_resize
        self.kapasitas = kapasitas
        self.batas_load_factor = batas_load_factor
        self.jumlah = 0
        self.jumlah_collision = 0
        self.jumlah_resize = 0
        self._bucket = [None] * kapasitas

    def fungsi_hash(self, key, kapasitas=None):
        m = kapasitas if kapasitas is not None else self.kapasitas
        h = 0
        for ch in str(key):
            h = h * 31 + ord(ch)
        return h % m

    def load_factor(self):
        return self.jumlah / self.kapasitas

    def __len__(self):
        return self.jumlah

    def insert(self, key, value):
        """Rata-rata O(1). Bila key sudah ada, nilainya diperbarui."""
        if (self.jumlah + 1) / self.kapasitas > self.batas_load_factor:
            self._resize()
        idx = self.fungsi_hash(key)
        if self._bucket[idx] is None:
            self._bucket[idx] = LinkedList()
        else:
            for pasangan in self._bucket[idx]:
                if pasangan[0] == key:
                    pasangan[1] = value
                    return False
            self.jumlah_collision += 1
        self._bucket[idx].insert_akhir([key, value])
        self.jumlah += 1
        return True

    def cari(self, key):
        idx = self.fungsi_hash(key)
        bucket = self._bucket[idx]
        if bucket is None:
            return None
        for pasangan in bucket:
            if pasangan[0] == key:
                return pasangan[1]
        return None

    def hapus(self, key):
        idx = self.fungsi_hash(key)
        bucket = self._bucket[idx]
        if bucket is None:
            return False
        hasil = bucket.hapus(lambda p: p[0] == key)
        if hasil is None:
            return False
        self.jumlah -= 1
        return True

    def _resize(self):
        kapasitas_lama = self.kapasitas
        bucket_lama = self._bucket
        self.kapasitas = kapasitas_lama * 2
        self._bucket = [None] * self.kapasitas
        self.jumlah = 0
        self.jumlah_collision = 0
        for bucket in bucket_lama:
            if bucket is None:
                continue
            for key, value in bucket:
                idx = self.fungsi_hash(key)
                if self._bucket[idx] is None:
                    self._bucket[idx] = LinkedList()
                else:
                    self.jumlah_collision += 1
                self._bucket[idx].insert_akhir([key, value])
                self.jumlah += 1
        self.jumlah_resize += 1
        if self.tampilkan_resize:
            print(f"[HashTable] Resize: kapasitas {kapasitas_lama} -> {self.kapasitas}")

    def semua_nilai(self):
        for bucket in self._bucket:
            if bucket is None:
                continue
            for _, value in bucket:
                yield value

    def info(self):
        terisi = 0
        terpanjang = 0
        for bucket in self._bucket:
            if bucket is not None and len(bucket) > 0:
                terisi += 1
                if len(bucket) > terpanjang:
                    terpanjang = len(bucket)
        print(f"Jumlah elemen (n)   : {self.jumlah}")
        print(f"Kapasitas (m)       : {self.kapasitas}")
        print(f"Load factor (n/m)   : {self.load_factor():.3f} (batas {self.batas_load_factor})")
        print(f"Bucket terisi       : {terisi}")
        print(f"Collision terjadi   : {self.jumlah_collision}")
        print(f"Chain terpanjang    : {terpanjang}")
        print(f"Jumlah resize       : {self.jumlah_resize}")

    def tampilkan_collision(self, maks=5):
        """Tampilkan bucket yang berisi lebih dari satu key (bukti collision)."""
        ditampilkan = 0
        for idx in range(self.kapasitas):
            bucket = self._bucket[idx]
            if bucket is not None and len(bucket) > 1:
                keys = [p[0] for p in bucket]
                print(f"Bucket {idx}: {' -> '.join(keys)}")
                ditampilkan += 1
                if ditampilkan >= maks:
                    return
        if ditampilkan == 0:
            print("Belum ada collision.")
