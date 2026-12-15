# Taman Sains Tata Surya — Proyek Individu Grafika Komputer

## Deskripsi

Taman Sains Tata Surya merupakan aplikasi visualisasi tata surya 3D interaktif yang dikembangkan menggunakan Python, NumPy, dan Matplotlib.

Aplikasi ini menampilkan objek-objek tata surya, meliputi Matahari, Bumi, Bulan, Mars, satelit buatan, dan wahana pengamat. Pengguna dapat mengamati pergerakan objek serta mengatur tampilan simulasi melalui berbagai fitur interaktif.

## Teknologi yang Digunakan

- Python
- NumPy
- Matplotlib
- Matplotlib Animation
- Matplotlib Widgets

## Instalasi

1. Pastikan Python 3.10 atau versi lebih baru sudah terpasang.
2. Download atau clone repository ini.
3. Buka terminal pada folder proyek.
4. Instal seluruh dependensi dengan perintah:

```bash
py -m pip install -r requirements.txt
```

5. Jalankan aplikasi menggunakan perintah:

```bash
py solar_system.py
```

Gunakan backend GUI Matplotlib seperti TkAgg atau QtAgg agar fitur interaksi dan animasi dapat berjalan dengan baik.

## Fitur Aplikasi

1. Visualisasi tata surya dalam bentuk 3D.
2. Animasi pergerakan objek tata surya.
3. Kontrol Pause dan Resume untuk menghentikan atau melanjutkan animasi.
4. Reset Kamera untuk mengembalikan sudut pandang awal.
5. Pengaturan proyeksi Ortografis dan Perspektif.
6. Fitur menampilkan dan menyembunyikan orbit.
7. Mode Gelap dan Mode Terang.
8. Slider untuk mengatur kecepatan animasi.
9. Interaksi kamera menggunakan mouse.

## Panduan Kontrol

- Drag mouse pada area 3D: memutar sudut pandang kamera.
- Scroll mouse: memperbesar atau memperkecil tampilan.
- Pause / Resume: menghentikan atau melanjutkan animasi.
- Reset Kamera: mengembalikan sudut kamera awal.
- Ortografis / Perspektif: mengganti proyeksi kamera.
- Sembunyikan Orbit / Tampilkan Orbit: mengatur visibilitas lintasan.
- Mode Gelap / Mode Terang: mengganti tampilan latar.
- Slider Kecepatan: mengatur laju animasi.

## Transformasi dan Hierarki

- **Bumi:** berevolusi pada lintasan melingkar dengan radius 5 satuan dan mengalami rotasi permukaan.
- **Bulan:** bergerak mengelilingi Bumi dengan radius orbit lokal 1,25 satuan.
- **Mars:** bergerak pada orbit dengan radius 8,5 satuan.
- **Satelit:** bergerak pada orbit lokal Bumi dengan radius 0,72 satuan.
- **Wahana Pengamat:** bergerak pada lintasan luar dengan radius 10 satuan.

Skala ukuran dan periode orbit disederhanakan agar seluruh objek dapat ditampilkan dalam satu scene.

## Dokumentasi Aplikasi

Screenshot fitur aplikasi:

- `TampilanAwal.png` — tampilan awal aplikasi.
- `AnimasiPause.png` — fitur jeda animasi.
- `ModeGelap.png` — tampilan mode gelap.
- `ModeTerang.png` — tampilan mode terang.
- `Ortografis.png` — proyeksi ortografis.
- `Perspektif.png` — proyeksi perspektif.
- `PengaturanKecepatan.png` — pengaturan kecepatan animasi.
- `SembunyikanOrbit.png` — fitur menyembunyikan orbit.

## Struktur Repository

| Nama File | Keterangan |
|---|---|
| `solar_system.py` | Program utama aplikasi |
| `requirements.txt` | Daftar dependensi Python |
| `README.md` | Dokumentasi dan panduan penggunaan |
| `Laporan_TugasBesar.pdf` | Laporan tugas besar |
| `Presentasi_TugasBesar.pptx` | File presentasi tugas besar |
| `AnimasiPause.png` | Dokumentasi fitur animasi |
| `ModeGelap.png` | Dokumentasi mode gelap |
| `ModeTerang.png` | Dokumentasi mode terang |
| `Ortografis.png` | Dokumentasi proyeksi ortografis |
| `Perspektif.png` | Dokumentasi proyeksi perspektif |
| `PengaturanKecepatan.png` | Dokumentasi pengaturan kecepatan |
| `SembunyikanOrbit.png` | Dokumentasi visibilitas orbit |
| `TampilanAwal.png` | Dokumentasi tampilan awal |

## Batasan

Pola permukaan Bumi merupakan tekstur prosedural sederhana, bukan peta geografis. Ukuran dan periode orbit tidak menggunakan skala astronomis sebenarnya. Mode terang dan gelap menyimulasikan perubahan tampilan latar, bukan perhitungan pencahayaan fisik.

## Penutup

Proyek ini dibuat sebagai pemenuhan Tugas Besar mata kuliah Grafika Komputer dengan menerapkan konsep visualisasi 3D, transformasi objek, animasi, serta interaksi pengguna menggunakan Python.
