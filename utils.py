import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def muat_dan_gabung_data(info_path, assess_path):
    df_info = pd.read_csv(info_path)
    df_assess = pd.read_csv(assess_path)
    
    df_score = df_assess.groupby('id_student').agg(
        rata_rata_nilai=('score', 'mean'),
        total_tugas=('id_assessment', 'count')
    ).reset_index()
    
    df_master = pd.merge(df_info, df_score, on='id_student', how='inner')
    return df_master

def hitung_statistik_ringkas(df):
    """Menghitung ringkasan statistik untuk ditulis ke file teks."""
    ringkasan = []
    ringkasan.append("=== ANALISIS STATISTIK PERFORMA MAHASISWA (OULAD) ===")
    ringkasan.append(f"Total Sampel Mahasiswa: {len(df)} orang\n")
    
    stats_numeric = df[['rata_rata_nilai', 'studied_credits', 'total_tugas']].describe()
    ringkasan.append("--- Statistik Deskriptif Fitur Numerik ---")
    ringkasan.append(stats_numeric.to_string())
    ringkasan.append("\n")
    
    ringkasan.append("--- Rata-rata Nilai Berdasarkan Hasil Akhir (Final Result) ---")
    group_result = df.groupby('final_result')['rata_rata_nilai'].mean().reset_index()
    ringkasan.append(group_result.to_string(index=False))
    ringkasan.append("\n")
    
    ringkasan.append("--- Rata-rata Beban SKS Berdasarkan Hasil Akhir ---")
    group_credits = df.groupby('final_result')['studied_credits'].mean().reset_index()
    ringkasan.append(group_credits.to_string(index=False))
    
    return "\n".join(ringkasan)

def simpan_ke_txt(konten, file_output):
    """Menulis hasil analisis ke dalam file .txt lokal (Kriteria I/O)."""
    with open(file_output, 'w', encoding='utf-8') as f:
        f.write(konten)
    print(f"[INFO] Hasil statistik berhasil ditulis ke {file_output}")

def buat_dan_simpan_grafik(df, output_img1, output_img2):
    """Membuat minimal 2 visualisasi data menggunakan Matplotlib/Seaborn."""
    sns.set_theme(style="whitegrid")
    
    plt.figure(figsize=(9, 5))
    sns.boxplot(data=df, x='final_result', y='rata_rata_nilai', 
                order=['Distinction', 'Pass', 'Fail', 'Withdrawn'], palette='Set2')
    plt.title('Distribusi Rata-rata Nilai berdasarkan Status Kelulusan Akhir')
    plt.xlabel('Status Akhir (Final Result)')
    plt.ylabel('Rata-rata Nilai Mahasiswa')
    plt.tight_layout()
    plt.savefig(output_img1, dpi=150)
    plt.close()
    print(f"[INFO] Grafik 1 berhasil disimpan ke {output_img1}")
    
    plt.figure(figsize=(9, 5))
    sns.barplot(data=df, x='final_result', y='studied_credits', 
                order=['Distinction', 'Pass', 'Fail', 'Withdrawn'], palette='Set2', errorbar=None)
    plt.title('Rata-rata Beban SKS yang Diambil berdasarkan Status Kelulusan Akhir')
    plt.xlabel('Status Akhir (Final Result)')
    plt.ylabel('Rata-rata Beban SKS')
    plt.tight_layout()
    plt.savefig(output_img2, dpi=150)
    plt.close()
    print(f"[INFO] Grafik 2 berhasil disimpan ke {output_img2}")