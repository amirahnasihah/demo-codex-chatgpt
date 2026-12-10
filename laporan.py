"""Ringkasan tiket helpdesk (data sintetik). Guna: python3 laporan.py data/tiket.csv"""
import csv, sys
from collections import Counter


def baca(path):
    with open(path, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def ikut_kategori(rows):
    return Counter(r["kategori"] for r in rows)


def purata_minit(rows):
    """Purata minit untuk tiket Selesai."""
    nilai = [int(r["minit_selesai"]) for r in rows if r["status"] == "Selesai"]  # BUG: '-' dan '' akan crash
    return sum(nilai) / len(nilai)


def kadar_selesai(rows):
    selesai = sum(1 for r in rows if r["status"] == "Selesai")
    return round(selesai / len(rows) * 100)  # BUG: senarai kosong -> ZeroDivisionError


if __name__ == "__main__":
    rows = baca(sys.argv[1] if len(sys.argv) > 1 else "data/tiket.csv")
    print(f"Jumlah tiket: {len(rows)}")
    for k, n in ikut_kategori(rows).most_common():
        print(f"  {k:<22} {n}")
    print(f"Kadar selesai: {kadar_selesai(rows)}%")
    print(f"Purata masa selesai: {purata_minit(rows):.0f} minit")
