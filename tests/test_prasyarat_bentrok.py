import pytest

from app.krs_manager import KRSManager
from app.database import Base, engine, SessionLocal
from app.models import Mahasiswa, MataKuliah, Prerequisite

# Pastikan tabel sudah ada
Base.metadata.create_all(bind=engine)


def setup_module(_):
    db = SessionLocal()

    # Bersihkan data lama (biar test repeatable)
    db.query(Prerequisite).delete()
    db.query(MataKuliah).delete()
    db.query(Mahasiswa).delete()
    db.commit()

    # Tambah 1 mahasiswa
    m = Mahasiswa(nim="111", nama="Tester", angkatan=2022)
    db.add(m)

    # MK1: SENIN 08.00–10.00
    mk1 = MataKuliah(
        kode_mk="A",
        nama="MK Dasar",
        sks=3,
        hari="SENIN",
        jam_mulai="08:00",
        jam_selesai="10:00",
    )

    # MK2: SENIN 09.00–11.00 (bentrok dengan MK1)
    mk2 = MataKuliah(
        kode_mk="B",
        nama="MK Bentrok",
        sks=3,
        hari="SENIN",
        jam_mulai="09:00",
        jam_selesai="11:00",
    )

    # MK3: punya prasyarat A
    mk3 = MataKuliah(
        kode_mk="C",
        nama="MK Lanjut",
        sks=3,
    )

    db.add_all([mk1, mk2, mk3])
    db.add(Prerequisite(mk="C", mk_prasyarat="A"))

    db.commit()
    db.close()


def test_prasyarat_tidak_terpenuhi():
    man = KRSManager()
    # Mahasiswa 111 belum pernah lulus MK A, tapi langsung ambil C
    with pytest.raises(Exception) as excinfo:
        man.add_course("111", "C", 1, "2024/2025")

    assert "Prasyarat tidak terpenuhi" in str(excinfo.value)


def test_jadwal_bentrok():
    man = KRSManager()
    # Tambah MK A dulu (harusnya aman)
    man.add_course("111", "A", 1, "2024/2025")

    # Tambah MK B yang jadwalnya bentrok → harus error
    with pytest.raises(Exception) as excinfo:
        man.add_course("111", "B", 1, "2024/2025")

    assert "Jadwal bentrok" in str(excinfo.value)
