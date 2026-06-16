# Green Jobs Indonesia 2030 Dashboard - Final V3

Dashboard interaktif pendamping poster infografis Green Jobs Indonesia.

## Perbaikan V3
1. Warna teks tab, axis, tick label, dan legend grafik dibuat lebih gelap agar terbaca.
2. Toolbar Plotly disembunyikan agar tampilan lebih clean.
3. Grafik Indeks Potensi diubah menjadi horizontal ranking bar chart.
4. Scatter plot dipindahkan ke tab "Hubungan Data" sebagai analisis tambahan.
5. Ditambahkan ranking card untuk sektor terbaik.
6. Warna dan tampilan dashboard dibuat lebih mendekati poster.

## Tools
- Python
- Streamlit
- Pandas
- Plotly

## Cara menjalankan

Buka terminal pada folder ini, lalu jalankan:

```powershell
python -m venv .venv
.\.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python -m streamlit run app.py
```

Jika virtual environment sudah pernah dibuat dan library sudah terinstall, cukup jalankan:

```powershell
.\.venv\Scripts\activate
python -m streamlit run app.py
```

## File Data
Data dapat diedit melalui file CSV:
- data_kpi.csv
- data_ebt.csv
- data_sektor.csv
- data_green_jobs.csv
- data_wilayah.csv
- data_skills.csv
- data_sources.csv
