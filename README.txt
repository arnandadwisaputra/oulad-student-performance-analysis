===========================================================
DOKUMENTASI PROYEK AKHIR - PENGANTAR SAIN DATA (ST426)
UNIVERSITAS AMIKOM YOGYAKARTA
===========================================================

1. IDENTITAS
    Kelompok 9:
    -
    -
    -
    -
    -
    

2. DESKRIPSI PROYEK
   Proyek sains data ini bertujuan untuk menganalisis Open University 
   Learning Analytics Dataset (OULAD), khususnya melihat hubungan korelasi 
   antara performa akademik (rata-rata nilai tugas), beban studi (jumlah 
   SKS yang diambil) terhadap hasil kelulusan akhir mahasiswa.

3. STRUKTUR DIREKTORI PROYEK
   proyek_akhir_ST426/
   │
   ├── dataset/
   │   ├── studentAssessment.csv # Dataset nilai tugas mahasiswa
   │   └── studentInfo.csv       # Dataset profil mahasiswa
   │
   ├── output png/
   │   ├── grafik_nilai_vs_hasil.png # Output visualisasi boxplot nilai
   │   └── grafik_sks_vs_hasil.png   # Output visualisasi barplot beban SKS
   │
   ├── main.py                  # File utama pengeksekusi program
   ├── utils.py                 # Modul kustom penampung fungsi analisis
   ├── hasil_analisis.txt       # Output file teks ringkasan statistik (I/O)
   └── README.txt               # File dokumentasi ini

4. PANDUAN MENJALANKAN PROGRAM
   - Buka terminal pada direktori folder proyek ini.
   - Jalankan perintah eksekusi berikut:
     python main.py
   - Program akan memproses data secara otomatis dan mengisi folder 'output png'.