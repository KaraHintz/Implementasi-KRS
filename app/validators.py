from __future__ import annotations

from dataclasses import dataclass
from typing import Optional

from sqlalchemy import func

from .models import KRS, KRSDetail, MataKuliah, Prerequisite, KHS

MAX_SKS = 24


@dataclass
class ValidationResult:
    ok: bool
    message: Optional[str] = None

    @staticmethod
    def success() -> "ValidationResult":
        return ValidationResult(True, None)

    @staticmethod
    def fail(msg: str) -> "ValidationResult":
        return ValidationResult(False, msg)


class Validator:
    def __init__(self, next_validator: "Validator | None" = None) -> None:
        self._next = next_validator

    def validate(self, krs_id: int, db_session) -> ValidationResult:
        raise NotImplementedError

    def handle(self, krs_id: int, db_session) -> ValidationResult:
        result = self.validate(krs_id, db_session)
        if not result.ok:
            return result
        if self._next:
            return self._next.handle(krs_id, db_session)
        return result


class SKSValidator(Validator):
    def validate(self, krs_id: int, db_session) -> ValidationResult:
        total_sks = (
            db_session.query(func.sum(MataKuliah.sks))
            .join(KRSDetail, KRSDetail.kode_mk == MataKuliah.kode_mk)
            .filter(KRSDetail.krs_id == krs_id)
            .scalar()
        ) or 0

        if total_sks > MAX_SKS:
            return ValidationResult.fail(f"Total SKS {total_sks} melebihi batas {MAX_SKS}")
        return ValidationResult.success()


class PrerequisiteValidator(Validator):
    def validate(self, krs_id: int, db_session) -> ValidationResult:
        krs = db_session.query(KRS).filter_by(id=krs_id).one()
        details = db_session.query(KRSDetail).filter_by(krs_id=krs_id).all()

        unmet: list[tuple[str, str]] = []

        for d in details:
            kode_mk = d.kode_mk
            prereqs = (
                db_session.query(Prerequisite.mk_prasyarat)
                .filter(Prerequisite.mk == kode_mk)
                .all()
            )
            prereq_codes = [p.mk_prasyarat for p in prereqs]

            if not prereq_codes:
                continue

            passed = (
                db_session.query(KHS.kode_mk)
                .filter(
                    KHS.nim == krs.nim,
                    KHS.kode_mk.in_(prereq_codes),
                    KHS.nilai_huruf.in_(["A", "B", "C"]),
                )
                .all()
            )
            passed_codes = {p.kode_mk for p in passed}

            for pr in prereq_codes:
                if pr not in passed_codes:
                    unmet.append((kode_mk, pr))

        if unmet:
            msgs = [f"{mk} butuh {pr}" for mk, pr in unmet]
            return ValidationResult.fail("Prasyarat tidak terpenuhi: " + ", ".join(msgs))

        return ValidationResult.success()


class ConflictValidator(Validator):
    def validate(self, krs_id: int, db_session) -> ValidationResult:
        rows = (
            db_session.query(
                KRSDetail.kode_mk,
                MataKuliah.hari,
                MataKuliah.jam_mulai,
                MataKuliah.jam_selesai,
            )
            .join(MataKuliah, MataKuliah.kode_mk == KRSDetail.kode_mk)
            .filter(KRSDetail.krs_id == krs_id)
            .all()
        )

        for i in range(len(rows)):
            mk1, hari1, mulai1, selesai1 = rows[i]
            for j in range(i + 1, len(rows)):
                mk2, hari2, mulai2, selesai2 = rows[j]
                if not hari1 or not hari2:
                    continue
                if hari1 != hari2:
                    continue
                if (mulai1 and selesai1 and mulai2 and selesai2) and (mulai1 < selesai2) and (mulai2 < selesai1):
                    return ValidationResult.fail(
                        f"Jadwal bentrok: {mk1} dengan {mk2} pada {hari1}"
                    )

        return ValidationResult.success()


class DuplicateValidator(Validator):
    def validate(self, krs_id: int, db_session) -> ValidationResult:
        dup = (
            db_session.query(
                KRSDetail.kode_mk,
                func.count(KRSDetail.id).label("cnt"),
            )
            .filter(KRSDetail.krs_id == krs_id)
            .group_by(KRSDetail.kode_mk)
            .having(func.count(KRSDetail.id) > 1)
            .all()
        )
        if dup:
            mk_list = ", ".join([d.kode_mk for d in dup])
            return ValidationResult.fail(f"Double enrollment terdeteksi: {mk_list}")
        return ValidationResult.success()


def build_validator_chain() -> Validator:
    return SKSValidator(
        PrerequisiteValidator(
            ConflictValidator(
                DuplicateValidator(None)
            )
        )
    )
