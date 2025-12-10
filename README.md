# 🚀 Regresi Playground (Linear & Multiple)

Aplikasi Streamlit interaktif ini dibuat untuk mendemonstrasikan bagaimana model **Regresi Linear** bekerja, mulai dari kasus sederhana (Simple Linear Regression / 1 fitur) hingga kasus kompleks (Multiple Linear Regression / $>2$ fitur).

Tujuan utama adalah memvisualisasikan **geometri** model regresi (garis 2D, bidang 3D) dan **dampak** setiap fitur (koefisien) terhadap prediksi nilai ujian.

## ⚙️ Persyaratan Sistem

Pastikan kamu sudah menginstal:

- Python 3.8+
- pip (Packet Installer for Python)

## 📦 Cara Instalasi dan Menjalankan (Wajib Pakai VENV!)

Menggunakan *Virtual Environment* (venv) adalah langkah **kritis** agar *library* proyek ini tidak mengganggu proyek Python-mu yang lain.

### Langkah 1: Persiapan File

1. Buat folder baru untuk proyek ini, misalnya `streamlit_regresi_app`.
2. Simpan kode Streamlit (`app.py`) di atas ke dalam folder tersebut.
3. Buat file bernama `requirements.txt` di folder yang sama, dan isi dengan daftar *library* berikut:

**`requirements.txt`**

```
streamlit
pandas
numpy
scikit-learn
plotly

```

### Langkah 2: Membuat dan Mengaktifkan Virtual Environment (venv)

Buka Terminal/Command Prompt, lalu navigasikan ke folder proyek:

```
cd streamlit_regresi_app

```

Buat *Virtual Environment*:

```
# Untuk Windows / macOS / Linux
python -m venv venv

```

Aktifkan *Virtual Environment* yang baru dibuat:

```
# Untuk macOS dan Linux
source venv/bin/activate

# Untuk Windows (Command Prompt)
venv\Scripts\activate

# Untuk Windows (PowerShell)
.\venv\Scripts\Activate.ps1

```

> 💡 Kritis: Setelah diaktifkan, pastikan kamu melihat (venv) di awal prompt terminal kamu.
> 

### Langkah 3: Instalasi Dependencies

Instal semua *library* dari `requirements.txt` di dalam *Virtual Environment* yang aktif:

```
pip install -r requirements.txt

```

### Langkah 4: Menjalankan Aplikasi

Setelah semua instalasi selesai, jalankan aplikasi Streamlit:

```
streamlit run app.py

```

Aplikasi akan otomatis terbuka di *browser* kamu (biasanya di `http://localhost:8501`).

## 👩‍🔬 Eksplorasi Aplikasi

Aplikasi ini memiliki tiga mode visualisasi utama, tergantung pada jumlah fitur (variabel X) yang kamu pilih di sidebar:

| Jumlah Fitur (X) | Mode Visualisasi | Geometri Model | Analisis Kritis |
| --- | --- | --- | --- |
| **1** | Simple Linear Regression (SLR) | **Garis Lurus** (2D) | Melihat seberapa rapi data tersebar di sekitar garis prediksi. |
| **2** | Multiple Linear Regression (MLR) | **Bidang Datar** (3D Plane) | **Grafik 3D Plotly bisa kamu putar** untuk melihat bagaimana bidang regresi (Plane) menyesuaikan data. |
| $\ge$ **3** | Multiple Linear Regression (MLR) | Analisis Koefisien & Aktual vs Prediksi | Karena tidak bisa digambar dalam 3D, fokus pada bobot fitur (koefisien) dan seberapa dekat prediksi ke nilai aktual (garis Y=X). |

### Tips Eksplorasi

1. **Coba `Jam Belajar` (1 Fitur)**: R2 score pasti tinggi (mendekati 1.0) karena data *dummy* dibuat agar fitur ini sangat berpengaruh (koefisien 5).
2. **Coba `Ukuran Sepatu (Noise)` (1 Fitur)**: R2 score akan rendah (mendekati 0). Ini menunjukkan model mengabaikan fitur ini karena tidak ada korelasi.
3. **Coba `Jam Belajar` dan `Main Game (Jam)` (2 Fitur)**: Putar grafik 3D! Kamu akan melihat Bidang Regresi miring naik ke arah `Jam Belajar` dan miring ke bawah ke arah `Main Game (Jam)`, merefleksikan bobot positif dan negatif yang diberikan model.