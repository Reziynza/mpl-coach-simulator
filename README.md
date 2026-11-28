# MPL Coach Simulator — Streamlit

Paket ini membungkus aplikasi HTML MPL Coach Simulator asli agar dapat dijalankan melalui Streamlit Community Cloud. File HTML dan seluruh aset dari folder proyek utama disertakan. Salinan lama di folder `MPL - Salin` tidak disertakan karena merupakan duplikat versi HTML yang lebih lama.

## Struktur repository

```text
.
├── app.py
├── mpl.html
├── requirements.txt
├── README.md
├── .streamlit/
│   └── config.toml
└── static/
    ├── assets/
    │   ├── players/
    │   ├── teams/
    │   ├── team-history/
    │   ├── career-achievements/
    │   └── ...
    └── png/
```

## Deploy ke Streamlit Community Cloud

1. Ekstrak ZIP ini di komputer.
2. Clone repository GitHub yang sudah dibuat dengan GitHub Desktop.
3. Salin **seluruh isi folder hasil ekstrak** ke folder lokal repository hasil Clone (jangan menimpa atau menghapus folder `.git`).
4. Di GitHub Desktop, isi ringkasan commit, klik **Commit to main**, lalu klik **Push origin**.
5. Di Streamlit Community Cloud, pilih repository tersebut, branch `main`, dan Main file path `app.py`, lalu Deploy.

## Catatan

- `app.py` berada di folder utama repository, bukan di dalam `static`.
- `static` berisi semua aset gambar, audio, dan file pendukung aplikasi.
- Static file serving diaktifkan melalui `.streamlit/config.toml`; HTML telah disesuaikan agar memuat aset dari `app/static/...`.
- Penyimpanan browser seperti `localStorage` tetap berada pada browser/perangkat masing-masing.
- Streamlit Community Cloud gratis dapat melakukan hibernasi saat tidak aktif; paket ini tidak menjamin uptime 24/7 tanpa henti.
