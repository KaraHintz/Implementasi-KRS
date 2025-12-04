from __future__ import annotations

from enum import Enum

from .database import SessionLocal
from .models import KRS, KRSDetail
from .validators import build_validator_chain, ValidationResult


class InvalidTransition(Exception):
    pass


class KRSStatus(str, Enum):
    DRAFT = "DRAFT"
    SUBMITTED = "SUBMITTED"
    APPROVED = "APPROVED"
    REVISION = "REVISION"


def transition_status(current: KRSStatus, action: str) -> KRSStatus:
    if current == KRSStatus.DRAFT:
        if action == "submit":
            return KRSStatus.SUBMITTED
        raise InvalidTransition(f"Tidak boleh {current} -> aksi {action}")

    if current == KRSStatus.SUBMITTED:
        if action == "approve":
            return KRSStatus.APPROVED
        if action == "reject":
            return KRSStatus.REVISION
        raise InvalidTransition(f"Tidak boleh {current} -> aksi {action}")

    if current == KRSStatus.REVISION:
        if action == "resubmit":
            return KRSStatus.SUBMITTED
        raise InvalidTransition(f"Tidak boleh {current} -> aksi {action}")

    if current == KRSStatus.APPROVED:
        raise InvalidTransition("KRS sudah APPROVED, tidak bisa diubah lagi")

    raise InvalidTransition(f"Aksi {action} tidak valid untuk status {current}")


class KRSManager:
    def __init__(self, db_session_factory=SessionLocal) -> None:
        self.db_session_factory = db_session_factory
        self.validator_chain = build_validator_chain()

    def _get_or_create_krs_draft(self, nim: str, semester: int, tahun_ajaran: str, db):
        krs = (
            db.query(KRS)
            .filter_by(nim=nim, semester=semester, tahun_ajaran=tahun_ajaran)
            .one_or_none()
        )
        if not krs:
            krs = KRS(
                nim=nim,
                semester=semester,
                tahun_ajaran=tahun_ajaran,
                status=KRSStatus.DRAFT.value,
            )
            db.add(krs)
            db.flush()
        return krs

    def add_course(self, nim: str, kode_mk: str, semester: int, tahun_ajaran: str) -> int:
        db = self.db_session_factory()
        try:
            krs = self._get_or_create_krs_draft(nim, semester, tahun_ajaran, db)

            if krs.status not in [KRSStatus.DRAFT.value, KRSStatus.REVISION.value]:
                raise Exception("Tidak bisa menambah MK di status " + krs.status)

            detail = KRSDetail(krs_id=krs.id, kode_mk=kode_mk)
            db.add(detail)
            db.flush()

            result = self.validator_chain.handle(krs.id, db)
            if not result.ok:
                db.rollback()
                raise Exception(result.message or "Validasi gagal")

            db.commit()
            return krs.id
        finally:
            db.close()

    def remove_course(self, nim: str, kode_mk: str, semester: int, tahun_ajaran: str) -> None:
        db = self.db_session_factory()
        try:
            krs = (
                db.query(KRS)
                .filter_by(nim=nim, semester=semester, tahun_ajaran=tahun_ajaran)
                .one()
            )
            if krs.status not in [KRSStatus.DRAFT.value, KRSStatus.REVISION.value]:
                raise Exception("Tidak bisa menghapus MK di status " + krs.status)

            db.query(KRSDetail).filter_by(krs_id=krs.id, kode_mk=kode_mk).delete()
            db.commit()
        finally:
            db.close()

    def validate_krs(self, nim: str, semester: int, tahun_ajaran: str) -> ValidationResult:
        db = self.db_session_factory()
        try:
            krs = (
                db.query(KRS)
                .filter_by(nim=nim, semester=semester, tahun_ajaran=tahun_ajaran)
                .one()
            )
            return self.validator_chain.handle(krs.id, db)
        finally:
            db.close()

    def submit_krs(self, nim: str, semester: int, tahun_ajaran: str) -> None:
        db = self.db_session_factory()
        try:
            krs = (
                db.query(KRS)
                .filter_by(nim=nim, semester=semester, tahun_ajaran=tahun_ajaran)
                .one()
            )

            result = self.validator_chain.handle(krs.id, db)
            if not result.ok:
                raise Exception(result.message or "Validasi gagal")

            new_status = transition_status(KRSStatus(krs.status), "submit")
            krs.status = new_status.value
            db.commit()
        finally:
            db.close()

    def approve_krs(self, krs_id: int, dosen_pa_id: int) -> None:
        db = self.db_session_factory()
        try:
            krs = db.query(KRS).filter_by(id=krs_id).one()

            new_status = transition_status(KRSStatus(krs.status), "approve")
            krs.status = new_status.value
            # kolom dosen_pa_id bisa ditambahkan ke model KRS jika ingin disimpan
            db.commit()
        finally:
            db.close()
