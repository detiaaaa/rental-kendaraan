class Kendaraan:
    """Class induk untuk semua kendaraan."""

    jenis = "kendaraan"
    biaya_tambahan = 0

    def __init__(self, id_kendaraan, nama, tarif):
        self.id_kendaraan = id_kendaraan
        self.nama = nama
        self.tarif = tarif  # tarif per hari
        self._penyewa = None  # encapsulation: hanya diubah lewat method

    @property
    def tersedia(self):
        return self._penyewa is None

    def sewa(self, penyewa):
        if not self.tersedia:
            raise ValueError("Kendaraan sedang disewa")
        self._penyewa = penyewa

    def kembalikan(self, hari):
        if self.tersedia:
            raise ValueError("Kendaraan tidak sedang disewa")
        total = self.hitung_biaya(hari)
        self._penyewa = None
        return total

    def hitung_biaya(self, hari):
        return self.tarif * hari + self.biaya_tambahan

    def to_dict(self):
        return {
            "id": self.id_kendaraan,
            "jenis": self.jenis,
            "nama": self.nama,
            "tarif": self.tarif,
            "tersedia": self.tersedia,
            "penyewa": self._penyewa,
        }


class Motor(Kendaraan):  # inheritance
    jenis = "motor"


class Mobil(Kendaraan):  # inheritance
    jenis = "mobil"
    biaya_tambahan = 50000  # biaya kebersihan

    def hitung_biaya(self, hari):  # polymorphism (method overriding)
        total = super().hitung_biaya(hari)
        if hari >= 7:
            total -= total // 10  # diskon 10%
        return total


class Rental:
    """Mengelola data sementara dengan dictionary {id: kendaraan}."""

    JENIS = {"motor": Motor, "mobil": Mobil}

    def __init__(self):
        self._data = {}
        self._id_berikutnya = 1

    def tambah(self, jenis, nama, tarif):
        kendaraan = self.JENIS[jenis](self._id_berikutnya, nama, tarif)
        self._data[kendaraan.id_kendaraan] = kendaraan
        self._id_berikutnya += 1
        return kendaraan

    def semua(self, hanya_tersedia=False):
        hasil = []  # list
        for kendaraan in self._data.values():
            if hanya_tersedia and not kendaraan.tersedia:
                continue
            hasil.append(kendaraan)
        return hasil

    def cari(self, id_kendaraan):
        if id_kendaraan not in self._data:
            raise KeyError("Kendaraan tidak ditemukan")
        return self._data[id_kendaraan]

    def hapus(self, id_kendaraan):
        if not self.cari(id_kendaraan).tersedia:
            raise ValueError("Kendaraan yang sedang disewa tidak bisa dihapus")
        del self._data[id_kendaraan]
