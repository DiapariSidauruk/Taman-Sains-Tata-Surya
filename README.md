# Taman Sains Tata Surya — Proyek Individu Grafika Komputer

## Deskripsi
Aplikasi visualisasi tata surya 3D interaktif menggunakan Python, NumPy, dan Matplotlib.
Model memuat Matahari, Bumi, Bulan, Mars, satelit buatan, dan wahana pengamat.

## Instalasi
1. Pastikan Python 3.10 atau lebih baru sudah terpasang.
2. Buka terminal pada folder proyek.
3. Jalankan:
   ```bash
   py -m pip install -r requirements.txt
   ```
4. Jalankan aplikasi:
   ```bash
   py solar_system.py
   ```

Gunakan backend GUI Matplotlib (misalnya TkAgg atau QtAgg). Jangan menjalankan aplikasi pada backend non-interaktif seperti `Agg` jika ingin memakai kontrol dan animasi.

## Kontrol
- Drag mouse pada area 3D: memutar sudut pandang kamera.
- Scroll mouse: zoom.
- Pause / Resume: menjeda atau melanjutkan animasi.
- Reset Kamera: mengembalikan sudut kamera awal.
- Ke Ortografis / Ke Perspektif: mengganti proyeksi kamera.
- Sembunyikan Orbit / Tampilkan Orbit: mengatur visibilitas lintasan.
- Mode Gelap / Mode Terang: mengganti tampilan latar untuk simulasi keadaan pencahayaan.
- Slider Kecepatan: mengatur laju animasi.

## Transformasi dan hierarki
- Bumi: revolusi direpresentasikan dengan translasi pusat Bumi pada lintasan melingkar beradius 5 satuan; rotasi permukaan sebesar 1,5 radian per satuan waktu animasi.
- Bulan: posisi Bulan dihitung dari posisi Bumi ditambah vektor orbit lokal beradius 1,25 satuan. Ini menunjukkan hubungan induk-anak.
- Mars: translasi pada orbit beradius 8,5 satuan dan rotasi visual.
- Satelit: bergerak pada orbit lokal Bumi beradius 0,72 satuan.
- Wahana pengamat: bergerak pada lintasan luar beradius 10 satuan; badan dan dua panel membentuk objek majemuk.
- Skala ukuran dan periode sengaja disederhanakan agar seluruh objek terbaca pada satu scene.

## Struktur folder
- `solar_system.py` — program utama.
- `requirements.txt` — dependensi.
- `README.md` — panduan instalasi dan kontrol.
- `Laporan_Tugas_Individu.docx` — laporan.
- `Presentasi_Tugas_Individu.pptx` — bahan presentasi.

## Batasan
Pola permukaan Bumi merupakan tekstur prosedural sederhana, bukan peta geografis. Ukuran dan periode orbit tidak menggunakan skala astronomis sebenarnya. Mode terang/gelap mensimulasikan perubahan pencahayaan melalui tampilan latar, bukan perhitungan pencahayaan fisik.
