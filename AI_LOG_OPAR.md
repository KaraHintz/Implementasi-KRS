# AI LOG + OPAR  
Modul KRS – Minggu 5–6  

Dokumen ini berisi catatan penggunaan AI serta analisis OPAR sesuai instruksi tugas.

---

# 1. AI LOG  
Catatan penggunaan AI selama proses pengerjaan modul KRS.

## 1.1. Aktivitas Menggunakan AI
Selama pengerjaan tugas ini, AI digunakan untuk:

1. Membantu menyusun struktur proyek backend (folder `app/`, `tests/`, dan konfigurasi).
2. Mendesain skema database (tabel `matakuliah`, `krs`, `krs_detail`, `prerequisite`, `khs`, `mahasiswa`).
3. Mengimplementasikan pola **Chain of Responsibility** untuk validator KRS.
4. Menyusun **state machine** status KRS (DRAFT, SUBMITTED, APPROVED, REVISION).
5. Membuat endpoint FastAPI untuk layanan KRS.
6. Menyediakan contoh-contoh test (unit test + property-based test).
7. Memperbaiki dan menyempurnakan kode berdasarkan instruksi soal.
8. Menyusun dokumentasi dan membantu penjelasan teknis.

## 1.2. Contoh Prompt Penting
Beberapa contoh prompt yang digunakan dalam proses:

- *"Buatkan validator KRS dengan pola chain of responsibility."*
- *"Tambahkan state machine untuk status KRS sesuai soal."*
- *"Tambahkan test untuk prasyarat gagal dan jadwal bentrok."*
- *"Gabungkan project menjadi satu folder dan buat ZIP."*
- *"Buatkan file AI_LOG_OPAR.md sesuai tugas."*

## 1.3. Evaluasi Penggunaan AI
AI memberikan percepatan signifikan dalam:

- Membuat struktur kode yang konsisten
- Menentukan arsitektur yang cocok
- Menyusun penjelasan teknis
- Membersihkan dan merapikan kode
- Menyediakan contoh test otomatis

Namun, hasil AI tetap diverifikasi secara manual untuk memastikan:

- Logika sesuai konteks akademik
- Susunan database sesuai kebutuhan
- Tidak ada kesalahan sintaks atau konsep
- Sesuai instruksi tugas

---

# 2. OPAR (Outcome – Process – Action – Reflection)

## 2.1. Outcome (Hasil)
Dari tugas ini, saya berhasil:

- Membuat modul KRS lengkap: database schema + service + validator + API.
- Mengimplementasikan state machine sesuai instruksi.
- Membuat testing berupa unit test dan property-based test.
- Memahami cara kerja validation chain, schedule conflict checking, dan prasyarat matakuliah.
- Menyusun dokumentasi proyek secara terstruktur.

Modul KRS yang dibuat dapat:
- Menambah/hapus mata kuliah
- Validasi prasyarat, SKS, bentrok jadwal, dan duplikasi
- Submit dan approve KRS
- Digunakan sebagai backend sistem akademik sederhana

## 2.2. Process (Proses)
Proses pengerjaan dilakukan dengan urutan:

1. Membaca soal dan memahami requirement.
2. Mendesain model database menggunakan SQLAlchemy.
3. Membuat validator chain sesuai urutan yang diminta.
4. Membuat class `KRSManager` sebagai pusat logika bisnis.
5. Mengimplementasikan state machine.
6. Membuat FastAPI endpoint.
7. Membuat unit test dan property-based test.
8. Memperbaiki dan melengkapi dokumen AI Log + OPAR.
9. Mengorganisir project dalam satu folder dan membuat ZIP.

## 2.3. Action (Tindakan)
Selama proses, saya melakukan:

- Review dan debugging kode AI sebelum digunakan.
- Menyesuaikan struktur tabel dengan kebutuhan validasi prasyarat.
- Menambahkan test tambahan untuk kasus penting (jadwal bentrok & prasyarat gagal).
- Melakukan refactoring untuk meningkatkan keterbacaan kode.
- Membuat dokumentasi agar proyek mudah dijalankan.

## 2.4. Reflection (Refleksi)
Dari pengerjaan tugas ini, saya belajar bahwa:

- AI mampu memberi arah dan mempercepat pekerjaan, tetapi tetap membutuhkan kontrol manusia.
- Memahami logika bisnis KRS jauh lebih penting daripada sekadar menulis kode.
- Validator chain dan state machine sangat cocok untuk proses akademik yang beraturan.
- Testing (terutama property-based test) sangat membantu memastikan aturan tidak dilanggar.
- Dokumentasi dan struktur proyek penting agar orang lain mudah memahami project.

---

# 3. Kesimpulan
Penggunaan AI sangat membantu dalam pengembangan modul KRS ini, namun seluruh komponen tetap ditinjau, diuji, dan disesuaikan secara manual untuk memenuhi tugas dengan benar dan memastikan tidak ada kesalahan logika.

Dokumen ini menjadi bukti transparansi penggunaan AI dan refleksi pembelajaran dalam proses pengembangan.

