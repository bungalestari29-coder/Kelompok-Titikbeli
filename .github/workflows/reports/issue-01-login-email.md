# Laporan Audit & Rencana Perbaikan — Issue #1

- **Objek Aplikasi:** TitikBeli (*e-commerce* UMKM lokal Bengkalis)
- **Issue Terkait:** #1 — Login gagal jika email mengandung huruf kapital
- **Jenis Pemeliharaan & Prioritas:** `corrective`, `priority: high`
- **Branch Kerja:** `fix/1-login-case-insensitive`

## Ringkasan Temuan
Pengguna yang memasukkan alamat email dengan huruf kapital (misalnya saat autokapitalisasi di HP) berisiko gagal masuk apabila proses autentikasi tidak menormalkan format email.

## Rencana Perbaikan Teknis
1. Terapkan normalisasi input email di sisi backend sebelum validasi kredensial:
   - `trim()` untuk menghapus spasi berlebih di awal/akhir.
   - `strtolower()` / `mb_strtolower()` untuk menyamakan huruf besar/kecil.
2. Pastikan penyimpanan email saat registrasi juga konsisten dalam huruf kecil.
3. Tambahkan pengujian regresi untuk akun dengan variasi huruf kapital dan spasi.

## Kriteria Penerimaan (Acceptance Criteria)
- Login dengan `user@titikbeli.id`, `User@titikbeli.id`, dan `USER@titikbeli.id` sama-sama berhasil jika password benar.
- Tidak ada *push* langsung ke `main`; perubahan masuk melalui Pull Request dengan `Closes #1` dan status CI hijau.
