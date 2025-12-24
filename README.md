# MentalCare AI - Sistem Deteksi Kesehatan Mental

![MentalCare AI](https://img.shields.io/badge/AI-Mental%20Health-6366f1)
![Python](https://img.shields.io/badge/Python-3.8+-blue)
![Flask](https://img.shields.io/badge/Flask-3.0-green)
![Machine Learning](https://img.shields.io/badge/ML-SVM%20%26%20Naive%20Bayes-orange)

Sistem cerdas berbasis web untuk mendeteksi kondisi kesehatan mental menggunakan algoritma machine learning **Support Vector Machine (SVM)** dan **Naive Bayes**. Aplikasi ini menganalisis respons kuesioner untuk memberikan prediksi tingkat depresi, kecemasan, dan stres dengan rekomendasi yang dipersonalisasi.

## ✨ Fitur Utama

- 🤖 **Dual Algorithm AI**: Menggunakan SVM dan Naive Bayes untuk hasil yang lebih akurat
- 📊 **Analisis Komprehensif**: Deteksi depresi, kecemasan, dan stres dengan skor detail
- ⚡ **Hasil Instan**: Prediksi real-time dalam hitungan detik
- 🎨 **UI Modern**: Desain glassmorphism dengan dark theme dan animasi smooth
- 📱 **Responsive**: Optimal di semua perangkat (desktop, tablet, mobile)
- 🔒 **Privasi Terjamin**: Data diproses lokal, tidak disimpan
- 💡 **Rekomendasi Personal**: Saran disesuaikan dengan kondisi pengguna

## 🛠️ Teknologi yang Digunakan

### Backend
- **Python 3.8+**
- **Flask 3.0** - Web framework
- **scikit-learn** - Machine learning library
- **NumPy & Pandas** - Data processing
- **Flask-CORS** - Cross-origin resource sharing

### Frontend
- **HTML5** - Semantic markup
- **CSS3** - Modern styling dengan glassmorphism
- **Vanilla JavaScript** - Interactive functionality
- **Google Fonts (Inter)** - Typography

### Machine Learning
- **Support Vector Machine (SVM)** - Kernel RBF dengan probability estimation
- **Naive Bayes (Gaussian)** - Probabilistic classifier
- **StandardScaler** - Feature normalization

## 📋 Persyaratan Sistem

- Python 3.8 atau lebih tinggi
- pip (Python package manager)
- Browser modern (Chrome, Firefox, Edge, Safari)

## 🚀 Instalasi dan Menjalankan

### 1. Clone atau Download Repository

```bash
cd "c:\laragon\www\MentalCare AI"
```

### 2. Install Dependencies Python

```bash
pip install -r requirements.txt
```

### 3. Jalankan Server Flask

```bash
python app.py
```

Server akan berjalan di `http://localhost:5000`

### 4. Buka Aplikasi Web

Buka file `index.html` di browser atau akses melalui web server lokal:

```bash
# Jika menggunakan Python built-in server
python -m http.server 8000
```

Kemudian buka `http://localhost:8000` di browser.

## 📖 Cara Menggunakan

1. **Buka Aplikasi**: Akses halaman web di browser
2. **Isi Kuesioner**: Jawab 20 pertanyaan dengan skala 1-5
   - 1 = Tidak Pernah
   - 5 = Sangat Sering
3. **Submit**: Klik tombol "Analisis Kesehatan Mental Saya"
4. **Lihat Hasil**: 
   - Prediksi dari SVM dan Naive Bayes
   - Skor kategori (Depresi, Kecemasan, Stres)
   - Rekomendasi personal
5. **Tes Ulang**: Klik "Tes Ulang" untuk analisis baru

## 🔬 Cara Kerja Sistem

### 1. Data Collection
Pengguna mengisi kuesioner 20 pertanyaan yang mencakup:
- Pola tidur dan nafsu makan
- Tingkat energi dan konsentrasi
- Interaksi sosial dan mood
- Gejala fisik dan psikologis

### 2. Preprocessing
- Validasi respons (skala 1-5)
- Ekstraksi fitur dari 20 pertanyaan
- Normalisasi menggunakan StandardScaler

### 3. Prediction
- **SVM**: Klasifikasi dengan kernel RBF
- **Naive Bayes**: Probabilistic classification
- Output: Severity level (Normal, Mild, Moderate, Severe)

### 4. Analysis
- Perhitungan skor kategori (Depresi, Kecemasan, Stres)
- Confidence score untuk setiap prediksi
- Probability distribution untuk semua severity levels

### 5. Recommendations
Sistem menghasilkan rekomendasi berdasarkan:
- Severity level yang diprediksi
- Skor kategori individual
- Best practices kesehatan mental

## 📊 API Endpoints

### `GET /`
Home endpoint dengan informasi API

### `GET /api/health`
Health check endpoint

**Response:**
```json
{
  "status": "healthy",
  "models_loaded": true
}
```

### `POST /api/predict`
Prediksi kesehatan mental

**Request:**
```json
{
  "responses": {
    "sleep_quality": 3,
    "appetite_change": 2,
    ...
  }
}
```

**Response:**
```json
{
  "success": true,
  "predictions": {
    "svm": {
      "severity": "Mild",
      "severity_code": 1,
      "confidence": 0.85,
      "probabilities": {...}
    },
    "naive_bayes": {...}
  },
  "category_scores": {
    "depression": 2.5,
    "anxiety": 3.1,
    "stress": 2.8,
    "overall": 2.8
  },
  "recommendations": [...]
}
```

### `POST /api/train`
Retrain models dengan data baru

## 🎨 Struktur File

```
MentalCare AI/
├── app.py                 # Flask API server
├── ml_models.py          # SVM & Naive Bayes implementations
├── data_processor.py     # Data preprocessing utilities
├── index.html            # Frontend HTML
├── styles.css            # CSS styling
├── script.js             # Frontend JavaScript
├── requirements.txt      # Python dependencies
├── .gitignore           # Git ignore rules
└── README.md            # Documentation
```

## ⚠️ Disclaimer

**PENTING**: Sistem ini adalah alat skrining awal dan **BUKAN pengganti diagnosis profesional**. 

- Hasil prediksi bersifat indikatif, bukan diagnosis medis
- Jika mengalami masalah kesehatan mental serius, konsultasikan dengan psikolog/psikiater berlisensi
- Dalam keadaan darurat, hubungi hotline kesehatan mental atau layanan darurat

## 🔮 Pengembangan Selanjutnya

- [ ] Integrasi database untuk menyimpan riwayat (opsional)
- [ ] Export hasil ke PDF
- [ ] Visualisasi grafik tren kesehatan mental
- [ ] Multi-language support
- [ ] Mobile app (React Native/Flutter)
- [ ] Integrasi dengan wearable devices
- [ ] Deep learning models (LSTM, Transformer)

## 📝 Lisensi

Proyek ini dibuat untuk tujuan edukasi dan penelitian.

## 👨‍💻 Pengembang

Dikembangkan dengan ❤️ menggunakan Machine Learning dan Modern Web Technologies.

---

**Kesehatan mental Anda penting. Jangan ragu untuk mencari bantuan profesional jika diperlukan.** 🧠💚
