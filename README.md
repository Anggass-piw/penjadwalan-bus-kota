# penjadwalan-bus-kota

Optimasi headway bus per jam dan penjadwalan blok jam awak bus dengan MILP (PuLP) untuk meminimalkan jumlah bus operasi.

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
