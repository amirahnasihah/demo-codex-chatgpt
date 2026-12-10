---
name: laporan-mingguan
description: Hasilkan laporan mingguan tiket helpdesk daripada data/tiket.csv dan simpan sebagai Markdown dalam laporan/. Guna bila diminta "laporan mingguan" atau oleh tugasan berjadual.
---

# Laporan mingguan tiket helpdesk

1. Jalankan `python3 laporan.py data/tiket.csv`. Jika gagal, laporkan ralat dan berhenti (jangan reka angka).
2. Kira juga daripada CSV: tiket **Kritikal** yang belum Selesai (senaraikan id + tajuk).
3. Tulis `laporan/laporan-YYYY-MM-DD.md` (tarikh hari ini) dengan bahagian:
   - Ringkasan (3 poin)
   - Jadual ikut kategori
   - Tiket Kritikal terbuka
   - Satu cadangan tindakan untuk minggu depan
4. Jangan ubah fail lain. Jangan commit.
5. Akhiri dengan satu baris: `Laporan siap: <path>`.
