# Dashboard Keterlambatan Penerbangan

Dashboard web interaktif untuk memvisualisasikan hasil analisis keterlambatan penerbangan (periode Juli 2026) yang diolah melalui Google Colab. Backend menggunakan **FastAPI** untuk menyajikan halaman web statis berbasis HTML/CSS/JavaScript dan **Chart.js** yang membaca ringkasan data CSV hasil analisis.

## Fitur Visualisasi

- **Ringkasan KPI**: total penerbangan terlambat (≥ 15 menit), rata-rata keterlambatan tiba, dan penyebab keterlambatan terbesar.
- **Peta Keterlambatan per Negara Bagian**: peta choropleth AS untuk rata-rata menit keterlambatan berangkat menurut negara bagian asal.
- **Rata-rata Keterlambatan per Maskapai**: grafik batang horizontal perbandingan rata-rata menit telat tiba antar maskapai.
- **Komposisi Penyebab per Maskapai**: heatmap persentase kontribusi penyebab (*Pesawat sebelumnya telat*, *Maskapai*, *NAS*, *Cuaca & keamanan*).
- **Tren Harian**: grafik jumlah penerbangan telat dan rata-rata menit telat tiba per hari.
- **10 Bandara Asal dengan Keterlambatan Terparah**: heatmap rata-rata menit keterlambatan menurut penyebab untuk bandara dengan minimal 100 penerbangan telat.
- **10 Rute dengan Keterlambatan Terbanyak**: tabel rute dengan keterlambatan terbanyak beserta jarak dan penyebab terbesarnya.

## Dependensi

### 1. Menjalankan Dashboard (Lokal / VS Code)
- **Python** 3.10+
- **Backend**:
  - `fastapi` (teruji pada `0.162.5`)
  - `uvicorn` (teruji pada `0.54.0`)
- **Frontend**:
  - `Chart.js` `4.4.1` dan font `Barlow` / `Barlow Condensed` (dimuat via CDN di `static/index.html`, membutuhkan koneksi internet saat dibuka di browser).

### 2. Menjalankan Ulang Analisis & Model (Google Colab)
Tidak perlu diinstal di lokal/VS Code jika hanya menjalankan dashboard. Hanya diperlukan saat menjalankan ulang notebook `data/Colab/01_Final_Report.ipynb` di Google Colab:
- `pyspark`
- `findspark`
- `pandas`
- `numpy`
- `matplotlib`
- `seaborn`
- `scikit-learn`

## Langkah Menjalankan

1. **Clone repositori** dan masuk ke direktori proyek:
   ```bash
   git clone <url-repo-anda>
   cd flight-dashboard
   ```

2. **Buat dan aktifkan virtual environment** (opsional, disarankan):
   - Windows (PowerShell):
     ```powershell
     python -m venv .venv
     .\.venv\Scripts\Activate.ps1
     ```
   - Linux / macOS:
     ```bash
     python3 -m venv .venv
     source .venv/bin/activate
     ```

3. **Instal dependensi backend**:
   ```bash
   pip install fastapi uvicorn
   ```

4. **Jalankan server**:
   ```bash
   uvicorn app:app
   ```

5. **Buka dashboard** melalui browser:
   ```text
   http://127.0.0.1:8000
   ```

## Struktur Folder

```text
flight-dashboard/
├── .gitignore
├── app.py                              # Server FastAPI untuk menyajikan folder static/
├── data/
│   ├── Colab/
│   │   └── 01_Final_Report.ipynb       # Notebook analisis data & pemodelan di Google Colab
│   └── flights_2026_07.csv             # Dataset mentah lokal (diabaikan oleh .gitignore)
└── static/
    ├── index.html                      # Halaman utama dashboard (HTML/CSS/JS + Chart.js)
    └── data/                           # Ringkasan CSV yang dibaca oleh dashboard
        ├── airline_cause_summary.csv
        ├── airline_delay_summary.csv
        ├── airport_cause_summary.csv
        ├── airport_delay_summary.csv
        ├── daily_delay_summary.csv
        ├── route_delay_summary.csv
        └── state_delay_summary.csv
```

## Dashboard

<img width="1362" height="825" alt="image" src="https://github.com/user-attachments/assets/369b0183-c921-4073-8656-96cfe4527ba8" />

<img width="1363" height="760" alt="image" src="https://github.com/user-attachments/assets/4a5888d9-a365-4142-926d-ff4fa92eb28f" />

<img width="1358" height="640" alt="image" src="https://github.com/user-attachments/assets/e9536b34-101c-4910-91bc-9615f32709b8" />

<img width="1362" height="668" alt="image" src="https://github.com/user-attachments/assets/8079f4eb-fcf4-4275-a85d-e36f5b958a81" />

<img width="1358" height="596" alt="image" src="https://github.com/user-attachments/assets/0df7ac5f-827f-4c84-966c-16e0523e6e58" />
