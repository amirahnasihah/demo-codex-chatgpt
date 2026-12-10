# demo-codex-chatgpt

Repo latihan untuk **Codex dalam app ChatGPT desktop**: ejen, subagent, skill dan tugasan berjadual (automations).
Data dalam `data/tiket.csv` ialah **data sintetik** (60 tiket helpdesk rekaan, Nov 2026).

| Fail | Guna |
|---|---|
| `laporan.py` | Ringkasan tiket (ada 2 bug sengaja) |
| `test_laporan.py` | 3 ujian; 2 gagal sebelum dibaiki |
| `AGENTS.md` | Arahan tetap untuk ejen |
| `.agents/skills/laporan-mingguan/` | Skill contoh untuk tugasan berjadual |

Cuba: `python3 -m unittest -v`
