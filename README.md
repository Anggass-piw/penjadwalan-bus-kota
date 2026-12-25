# penjadwalan-bus-kota

![Language](https://img.shields.io/badge/Language-Python-3776AB?style=flat-square)
![Category](https://img.shields.io/badge/Domain-Transportasi%20%26%20Mobilitas-6366F1?style=flat-square)
![Portfolio](https://img.shields.io/badge/Portfolio-Indonesia%20Applied%20Math-0F172A?style=flat-square)

Optimasi headway bus per jam dan penjadwalan blok jam awak bus dengan MILP (PuLP) untuk meminimalkan jumlah bus operasi.

![Preview penjadwalan-bus-kota](assets/preview.png)

## Struktur Proyek

```
penjadwalan-bus-kota/
├── .gitignore
├── requirements.txt
├── data/
│   ├── corridor_demand.csv
│   ├── fleet_specs.json
├── outputs/
├── src/
│   ├── export_schedule.py
│   ├── headway_optimizer.py
│   ├── timetable_milp.py
```

## Cara Menjalankan

```bash
pip install -r requirements.txt
python src/headway_optimizer.py
python src/timetable_milp.py
python src/export_schedule.py
```

Jadwal keberangkatan tersimpan di `outputs/jadwal_bus.csv`.

## Catatan Data

Data di folder `data/` adalah data sintetis/contoh yang dihasilkan dengan seed tetap
agar proyek dapat dijalankan langsung. Ganti dengan data asli (BMKG, BPS, OpenStreetMap,
dsb.) dengan skema kolom yang sama.

## Lisensi

MIT

---

> Bagian dari portofolio **100 Proyek Matematika Terapan & Pemodelan Data Indonesia** oleh [@Anggass-piw](https://github.com/Anggass-piw).
