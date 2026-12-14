"""Binary Search Tree dengan key ID Buku.

insert, cari, dan hapus ditulis iteratif agar aman untuk tree skewed.
Traversal preorder/inorder/postorder ditulis rekursif; untuk tree skewed
yang sangat dalam (> ~900 node) gunakan data acak, bukan data terurut.

Penanggung jawab: Daffie
"""

from stack import Stack


class NodeBST:
    def __init__(self, key, data):
        self.key = key
        self.data = data
        self.kiri = None
        self.kanan = None


class BST:
    def __init__(self):
        self.root = None
        self._jumlah = 0

    def __len__(self):
        return self._jumlah

    def insert(self, key, data):
        """Rata-rata O(log n); terburuk O(n) bila tree skewed.
        Mengembalikan False bila key sudah ada."""
        if self.root is None:
            self.root = NodeBST(key, data)
            self._jumlah += 1
            return True
        cur = self.root
        while True:
            if key == cur.key:
                return False
            if key < cur.key:
                if cur.kiri is None:
                    cur.kiri = NodeBST(key, data)
                    break
                cur = cur.kiri
            else:
                if cur.kanan is None:
                    cur.kanan = NodeBST(key, data)
                    break
                cur = cur.kanan
        self._jumlah += 1
        return True

    def cari(self, key):
        cur = self.root
        while cur is not None:
            if key == cur.key:
                return cur.data
            cur = cur.kiri if key < cur.key else cur.kanan
        return None

    def hapus(self, key):
        """Hapus node: 0 anak, 1 anak, atau 2 anak (pakai successor inorder)."""
        parent = None
        cur = self.root
        while cur is not None and cur.key != key:
            parent = cur
            cur = cur.kiri if key < cur.key else cur.kanan
        if cur is None:
            return False
        if cur.kiri is not None and cur.kanan is not None:
            sp = cur
            s = cur.kanan
            while s.kiri is not None:
                sp = s
                s = s.kiri
            cur.key, cur.data = s.key, s.data
            parent, cur = sp, s
        anak = cur.kiri if cur.kiri is not None else cur.kanan
        if parent is None:
            self.root = anak
        elif parent.kiri is cur:
            parent.kiri = anak
        else:
            parent.kanan = anak
        self._jumlah -= 1
        return True

    # ---- traversal (mengembalikan daftar key) ----
    def preorder(self):
        hasil = []
        self._preorder(self.root, hasil)
        return hasil

    def _preorder(self, node, hasil):
        if node is None:
            return
        hasil.append(node.key)
        self._preorder(node.kiri, hasil)
        self._preorder(node.kanan, hasil)

    def inorder(self):
        hasil = []
        self._inorder(self.root, hasil)
        return hasil

    def _inorder(self, node, hasil):
        if node is None:
            return
        self._inorder(node.kiri, hasil)
        hasil.append(node.key)
        self._inorder(node.kanan, hasil)

    def postorder(self):
        hasil = []
        self._postorder(self.root, hasil)
        return hasil

    def _postorder(self, node, hasil):
        if node is None:
            return
        self._postorder(node.kiri, hasil)
        self._postorder(node.kanan, hasil)
        hasil.append(node.key)

    def tinggi(self):
        """Tinggi tree (jumlah level) dihitung iteratif."""
        if self.root is None:
            return 0
        tertinggi = 0
        s = Stack()
        s.push((self.root, 1))
        while not s.kosong():
            node, level = s.pop()
            if level > tertinggi:
                tertinggi = level
            if node.kiri is not None:
                s.push((node.kiri, level + 1))
            if node.kanan is not None:
                s.push((node.kanan, level + 1))
        return tertinggi

    def tampilkan_bentuk(self, maks_level=6):
        """Cetak tree secara preorder (kanan dulu) dengan indentasi = level node."""
        if self.root is None:
            print("(tree kosong)")
            return
        s = Stack()
        s.push((self.root, 0))
        while not s.kosong():
            node, level = s.pop()
            if level >= maks_level:
                print("    " * level + "...")
                continue
            print("    " * level + str(node.key))
            # kiri dimasukkan lebih dulu agar kanan keluar (dicetak) lebih dulu
            if node.kiri is not None:
                s.push((node.kiri, level + 1))
            if node.kanan is not None:
                s.push((node.kanan, level + 1))

    def analisis_bentuk(self):
        n = self._jumlah
        t = self.tinggi()
        ideal = 0
        while (1 << ideal) - 1 < n:
            ideal += 1
        if n == 0:
            return "Tree kosong"
        if t <= ideal + 2:
            jenis = "relatif seimbang"
        elif t >= n // 2:
            jenis = "skewed (condong)"
        else:
            jenis = "kurang seimbang"
        return f"{n} node, tinggi {t} (tinggi ideal ~{ideal}) -> {jenis}"
