# Proyek Belajar FastAPI

Repositori ini berisi proyek pertama saya dalam mempelajari pembuatan REST API menggunakan **FastAPI** dan bahasa pemrograman **Python**.

## Daftar Endpoint

| Metode | Endpoint | Deskripsi |
| :--- | :--- | :--- |
| `GET` | `/` | Menampilkan pesan selamat datang di halaman utama |
| `GET` | `/sapa/{nama}` | Mengembalikan pesan sapaan sesuai nama yang dikirim di URL |

## Teknologi yang Digunakan

* **Python 3.8+**
* **FastAPI** — Framework untuk membangun API
* **Uvicorn** — Server lokal untuk menjalankan aplikasi FastAPI

## Struktur Folder

```text
belajar-fastapi/
├── main.py            # Kode utama endpoint FastAPI
├── requirements.txt   # Daftar library Python yang dibutuhkan
├── .gitignore         # Daftar file/folder yang diabaikan Git
└── README.md          # Dokumentasi proyek
```

## Cara Menjalankan Proyek di Komputer Lokal

1. **Unduh (clone) repositori ini:**
   ```bash
   git clone [https://github.com/USERNAME/Fast-API.git](https://github.com/USERNAME/Fast-API.git)
   cd Fast-API
   ```

2. **Buat dan aktifkan *virtual environment*:**
   ```bash
   python -m venv venv
   ```
   * **Windows:** `venv\Scripts\activate`
   * **Mac / Linux:** `source venv/bin/activate`

3. **Instal library yang dibutuhkan:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Jalankan server lokal:**
   ```bash
   uvicorn main:app --reload
   ```

5. **Buka di browser:**
   * Halaman utama API: `http://127.0.0.1:8000`
   * Dokumentasi interaktif (Swagger UI): `http://127.0.0.1:8000/docs`