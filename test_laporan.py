import unittest
from laporan import purata_minit, kadar_selesai


class UjiLaporan(unittest.TestCase):
    def test_purata_abaikan_nilai_kotor(self):
        rows = [{"status": "Selesai", "minit_selesai": "30"}, {"status": "Selesai", "minit_selesai": "-"},
                {"status": "Selesai", "minit_selesai": "90"}, {"status": "Baru", "minit_selesai": ""}]
        self.assertEqual(purata_minit(rows), 60)

    def test_kadar_selesai_senarai_kosong(self):
        self.assertEqual(kadar_selesai([]), 0)

    def test_kadar_selesai_biasa(self):
        self.assertEqual(kadar_selesai([{"status": "Selesai"}, {"status": "Baru"}]), 50)


if __name__ == "__main__":
    unittest.main()
