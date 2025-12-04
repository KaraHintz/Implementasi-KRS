from app.database import Base, engine

print("Membuat semua tabel dalam database...")
Base.metadata.create_all(bind=engine)
print("Selesai! Semua tabel berhasil dibuat.")
