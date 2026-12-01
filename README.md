# API Rental Kendaraan

REST API sederhana (Python + Flask) untuk mengelola penyewaan motor dan mobil.
Data disimpan sementara di memori, sehingga kembali ke awal saat aplikasi dimulai ulang.

## Identitas
- Nama : Detia Cindo Hameva
- NIM  : 2371020127
- Kelas: 7C
- Repositori: - Repositori: https://github.com/detiaaaa/rental-kendaraan

## Menjalankan dengan Docker
    docker build -t rental-kendaraan .
    docker run --rm -p 5000:5000 rental-kendaraan

## Endpoint
| Method | URL | Body JSON |
|---|---|---|
| GET | /kendaraan (opsional ?tersedia=true) | - |
| GET | /kendaraan/{id} | - |
| POST | /kendaraan | {"jenis": "motor", "nama": "...", "tarif": 80000} |
| PUT | /kendaraan/{id}/sewa | {"penyewa": "..."} |
| PUT | /kendaraan/{id}/kembali | {"hari": 3} |
| DELETE | /kendaraan/{id} | - |

## Biaya
Motor: tarif x hari. Mobil: tarif x hari + 50.000 biaya kebersihan, diskon 10% jika 7 hari atau lebih.

## Kode error
400 input salah, 404 tidak ditemukan, 405 method salah, 409 status bentrok, 500 kesalahan server.
