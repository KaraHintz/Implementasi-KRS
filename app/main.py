from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from app.database import Base, engine
from .krs_manager import KRSManager

app = FastAPI(title="Modul KRS")

@app.on_event("startup")
def on_startup():
    Base.metadata.create_all(bind=engine)


krs_manager = KRSManager()


class AddCourseRequest(BaseModel):
    kode_mk: str
    semester: int
    tahun_ajaran: str


@app.post("/krs/{nim}/courses")
def add_course(nim: str, body: AddCourseRequest):
    try:
        krs_id = krs_manager.add_course(
            nim=nim,
            kode_mk=body.kode_mk,
            semester=body.semester,
            tahun_ajaran=body.tahun_ajaran,
        )
        return {"krs_id": krs_id, "message": "Mata kuliah ditambahkan"}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.delete("/krs/{nim}/courses/{kode_mk}")
def remove_course(nim: str, kode_mk: str, semester: int, tahun_ajaran: str):
    try:
        krs_manager.remove_course(nim, kode_mk, semester, tahun_ajaran)
        return {"message": "Mata kuliah dihapus"}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.post("/krs/{nim}/submit")
def submit_krs(nim: str, semester: int, tahun_ajaran: str):
    try:
        krs_manager.submit_krs(nim, semester, tahun_ajaran)
        return {"message": "KRS berhasil disubmit"}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


class ApproveRequest(BaseModel):
    dosen_pa_id: int


@app.post("/krs/{krs_id}/approve")
def approve_krs(krs_id: int, body: ApproveRequest):
    try:
        krs_manager.approve_krs(krs_id, body.dosen_pa_id)
        return {"message": "KRS disetujui"}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
