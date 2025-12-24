# 📘 Buku Panduan Pengguna - MentalCare AI

Selamat datang di **MentalCare AI**! Aplikasi cerdas yang membantu mendeteksi indikasi awal kondisi kesehatan mental menggunakan kecerdasan buatan (Artificial Intelligence).

---

## 📋 Daftar Isi
1. [Tentang Aplikasi](#-tentang-aplikasi)
2. [Persiapan Sistem](#-persiapan-sistem)
3. [Cara Instalasi & Menjalankan](#-cara-instalasi--menjalankan)
4. [Panduan Penggunaan](#-panduan-penggunaan)
5. [Memahami Hasil Analisis](#-memahami-hasil-analisis)
6. [Bantuan & Masalah Umum](#-bantuan--masalah-umum)

---

## 🧠 Tentang Aplikasi

MentalCare AI adalah sistem pakar berbasis web yang dirancang untuk melakukan skrining awal kesehatan mental. Aplikasi ini menggunakan dua algoritma Machine Learning canggih:
*   **Support Vector Machine (SVM)**
*   **Naive Bayes**

Kedua algoritma ini bekerja sama untuk memprediksi tingkat risiko kesehatan mental (Normal, Ringan, Sedang, atau Parah) berdasarkan jawaban kuesioner Anda.

**⚠️ PENTING:** Aplikasi ini adalah alat bantu skrining, **BUKAN** pengganti diagnosis medis profesional.

---

## 💻 Persiapan Sistem

Sebelum menjalankan aplikasi, pastikan komputer Anda memiliki:

1.  **Python** (Versi 3.8 ke atas)
    *   Download di: [python.org](https://www.python.org/downloads/)
    *   *Catatan: Saat install, centang opsi "Add Python to PATH"*

2.  **Web Browser**
    *   Google Chrome, Microsoft Edge, atau Firefox (versi terbaru).

---

## 🚀 Cara Instalasi & Menjalankan

Ikuti langkah mudah ini untuk menghidupkan MentalCare AI di komputer Anda:

### Langkah 1: Buka Terminal
1.  Buka folder proyek `MentalCare AI`.
2.  Klik kanan di ruang kosong, pilih **"Open in Terminal"** (atau tekan `Shift + Klik Kanan` -> *Open PowerShell window here*).

### Langkah 2: Install Kebutuhan Sistem (Hanya Perlu Sekali)
Ketik perintah berikut di terminal, lalu tekan **Enter**:
```powershell
py -m pip install flask flask-cors numpy scikit-learn joblib pandas
```
*Tunggu hingga proses download selesai.*

### Langkah 3: Hidupkan Server AI
Ketik perintah ini untuk menyalakan "otak" aplikasi:
```powershell
py app.py
```
Jika berhasil, akan muncul tulisan:
> `Server running on http://localhost:5000`

**JANGAN TUTUP TERMINAL INI** selama Anda menggunakan aplikasi.

### Langkah 4: Buka Aplikasi
1. Buka browser Anda.
2. Akses alamat: `http://localhost/MentalCare%20AI/index.html`
   *(Atau cukup double-klik file `index.html` di folder proyek)*

---

## 📝 Panduan Penggunaan

1.  **Halaman Utama**
    *   Klik tombol **"Mulai Tes Gratis"** atau **"Tes Sekarang"** untuk memulai.

2.  **Mengisi Kuesioner**
    *   Akan muncul 20 pertanyaan seputar kondisi Anda dalam 2 minggu terakhir.
    *   Pilih jawaban yang paling sesuai:
        *   **Tidak Pernah** (Nilai 0) sampai **Selalu** (Nilai 5).
    *   Aplikasi akan otomatis lanjut ke pertanyaan berikutnya setelah Anda memilih.
    *   Gunakan tombol **"Sebelumnya"** jika ingin mengubah jawaban.

3.  **Melihat Hasil**
    *   Setelah pertanyaan ke-20, klik tombol **"Lihat Hasil Analisis"**.
    *   Tunggu beberapa detik, AI sedang berpikir... 🤖

---

## 📊 Memahami Hasil Analisis

Hasil Anda akan ditampilkan dalam format yang mudah dibaca:

### 1. Tingkat Keparahan
*   🟢 **Normal**: Kondisi mental stabil.
*   🟡 **Ringan (Mild)**: Ada sedikit gangguan, perlu perhatian mandiri.
*   🟠 **Sedang (Moderate)**: Gangguan cukup terasa, disarankan konseling.
*   🔴 **Parah (Severe)**: Sangat disarankan mencari bantuan profesional segera.

### 2. Skor Kategori
Aplikasi memecah skor Anda menjadi 3 aspek:
*   **Depresi**: Terkait suasana hati, harapan, dan energi.
*   **Kecemasan (Anxiety)**: Terkait rasa khawatir dan panik.
*   **Stres**: Terkait tekanan dan kelelahan mental.

### 3. Rekomendasi
Di bagian bawah, AI akan memberikan saran spesifik (Tips) berdasarkan kondisi Anda, misal: teknik relaksasi, pola tidur, atau saran medis.

---

## 🛠 Bantuan & Masalah Umum

**Masalah: Muncul pesan "Terjadi kesalahan: HTTP error! status: 400"**
*   **Solusi:** Pastikan Server Flask sudah menyala (lihat Langkah 3 di atas). Jika terminal tertutup, nyalakan ulang dengan `py app.py`.

**Masalah: "Python was not found"**
*   **Solusi:** Anda belum menginstall Python. Install dulu dari website resminya.

**Masalah: Hasil tidak muncul saat tombol diklik**
*   **Solusi:** Cek kembali apakah semua pertanyaan sudah dijawab. Aplikasi akan memberi peringatan jika ada yang terlewat.

---

*Dikembangkan dengan ❤️ oleh Tim FA Productions | MentalCare AI v1.0*
