# KRS Project (Modul KRS Minggu 5–6)

Proyek contoh implementasi modul KRS dengan:

- FastAPI (REST API)
- SQLAlchemy (ORM)
- SQLite (bisa diganti PostgreSQL)
- Chain of Responsibility untuk validasi
- State machine status KRS
- Pytest + Hypothesis untuk testing

## Cara Menjalankan

1. Buat virtualenv (opsional tapi disarankan):

```bash
python -m venv venv
source venv/bin/activate  # di Windows: venv\Scripts\activate
```

2. Install dependency:

```bash
pip install -r requirements.txt
```

3. Jalankan migrasi/table awal (sederhana, langsung create_all):

```bash
python -m app.database
```

4. Jalankan server:

```bash
uvicorn app.main:app --reload
```

5. Buka dokumentasi interaktif:

- Swagger: http://127.0.0.1:8000/docs
- Redoc:   http://127.0.0.1:8000/redoc

## Struktur Folder

- `app/`
  - `database.py`   : konfigurasi DB & Session
  - `models.py`     : ORM models (Mahasiswa, MataKuliah, KRS, dll)
  - `validators.py` : Validator chain (SKS, prasyarat, bentrok, duplikat)
  - `krs_manager.py`: State machine + service KRS
  - `main.py`       : FastAPI endpoints
- `tests/`
  - `test_property_based.py`
  - `test_krs_basic.py`

## Catatan

- Default DB: SQLite file `krs.db` di root project.
- Untuk gunakan PostgreSQL, ubah `DATABASE_URL` di `app/database.py`.
