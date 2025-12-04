from sqlalchemy import Column, Integer, String, Time, ForeignKey, UniqueConstraint, CHAR
from sqlalchemy.orm import relationship

from .database import Base


class Mahasiswa(Base):
    __tablename__ = "mahasiswa"

    nim = Column(String(20), primary_key=True, index=True)
    nama = Column(String(100), nullable=False)
    angkatan = Column(Integer, nullable=True)

    krs_list = relationship("KRS", back_populates="mahasiswa")


class MataKuliah(Base):
    __tablename__ = "matakuliah"

    kode_mk = Column(String(20), primary_key=True)
    nama = Column(String(100), nullable=False)
    sks = Column(Integer, nullable=False)
    hari = Column(String(10), nullable=True)
    jam_mulai = Column(Time, nullable=True)
    jam_selesai = Column(Time, nullable=True)

    __table_args__ = (
        UniqueConstraint("kode_mk", "hari", "jam_mulai", name="uq_mk_jadwal"),
    )

    krs_details = relationship("KRSDetail", back_populates="matakuliah")
    prereq_for = relationship("Prerequisite", foreign_keys="Prerequisite.mk", back_populates="mk_obj")
    prereq_as = relationship("Prerequisite", foreign_keys="Prerequisite.mk_prasyarat", back_populates="prasyarat_obj")


class Prerequisite(Base):
    __tablename__ = "prerequisite"

    id = Column(Integer, primary_key=True, autoincrement=True)
    mk = Column(String(20), ForeignKey("matakuliah.kode_mk", ondelete="CASCADE"), nullable=False)
    mk_prasyarat = Column(String(20), ForeignKey("matakuliah.kode_mk", ondelete="CASCADE"), nullable=False)

    mk_obj = relationship("MataKuliah", foreign_keys=[mk], back_populates="prereq_for")
    prasyarat_obj = relationship("MataKuliah", foreign_keys=[mk_prasyarat], back_populates="prereq_as")

    __table_args__ = (
        UniqueConstraint("mk", "mk_prasyarat", name="uq_prereq"),
    )


class KRS(Base):
    __tablename__ = "krs"

    id = Column(Integer, primary_key=True, autoincrement=True)
    nim = Column(String(20), ForeignKey("mahasiswa.nim"), nullable=False)
    semester = Column(Integer, nullable=False)
    tahun_ajaran = Column(String(9), nullable=False)
    status = Column(String(20), nullable=False, default="DRAFT")

    mahasiswa = relationship("Mahasiswa", back_populates="krs_list")
    details = relationship("KRSDetail", back_populates="krs", cascade="all, delete-orphan")

    __table_args__ = (
        UniqueConstraint("nim", "semester", "tahun_ajaran", name="uq_krs_per_semester"),
    )


class KRSDetail(Base):
    __tablename__ = "krs_detail"

    id = Column(Integer, primary_key=True, autoincrement=True)
    krs_id = Column(Integer, ForeignKey("krs.id", ondelete="CASCADE"), nullable=False)
    kode_mk = Column(String(20), ForeignKey("matakuliah.kode_mk"), nullable=False)

    krs = relationship("KRS", back_populates="details")
    matakuliah = relationship("MataKuliah", back_populates="krs_details")

    __table_args__ = (
        UniqueConstraint("krs_id", "kode_mk", name="uq_krs_mk"),
    )


class KHS(Base):
    __tablename__ = "khs"

    id = Column(Integer, primary_key=True, autoincrement=True)
    nim = Column(String(20), ForeignKey("mahasiswa.nim"), nullable=False)
    kode_mk = Column(String(20), ForeignKey("matakuliah.kode_mk"), nullable=False)
    semester = Column(Integer, nullable=False)
    tahun_ajaran = Column(String(9), nullable=False)
    nilai_huruf = Column(CHAR(2), nullable=False)
