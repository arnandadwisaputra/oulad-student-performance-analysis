import os
from utils import (
    muat_dan_gabung_data, 
    hitung_statistik_ringkas, 
    simpan_ke_txt, 
    buat_dan_simpan_grafik
)

def main():
    print("====== MEMULAI PROSES SAINS DATA ======")
    
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    
    info_path = os.path.join(BASE_DIR, 'dataset', 'studentInfo.csv')
    assess_path = os.path.join(BASE_DIR, 'dataset', 'studentAssessment.csv')
    
    txt_output = os.path.join(BASE_DIR, 'hasil_analisis.txt')
    grafik1_output = os.path.join(BASE_DIR, 'output png', 'grafik_nilai_vs_hasil.png')
    grafik2_output = os.path.join(BASE_DIR, 'output png', 'grafik_sks_vs_hasil.png')
    
    if not os.path.exists(info_path) or not os.path.exists(assess_path):
        print(f"\n[ERROR] File CSV tidak ditemukan!")
        print(f"Pastikan file ada di: {os.path.join(BASE_DIR, 'dataset')}")
        return

    print("[1/4] Memuat dan menggabungkan dataset...")
    df_master = muat_dan_gabung_data(info_path, assess_path)
    
    print("[2/4] Menghitung ringkasan statistik data...")
    konten_analisis = hitung_statistik_ringkas(df_master)
    
    print("[3/4] Menulis ringkasan ke file teks lokal...")
    simpan_ke_txt(konten_analisis, txt_output)
    
    print("[4/4] Membuat dan menyimpan grafik ke folder 'output png'...")
    buat_dan_simpan_grafik(df_master, grafik1_output, grafik2_output)
    
    print("\n====== PROSES SELESAI DENGAN SUKSES ======")

if __name__ == '__main__':
    main()