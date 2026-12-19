# Issue #1 — Normalisasi Email Login (TitikBeli)

- Aturan: `trim()` + `strtolower()` / `mb_strtolower()` sebelum cek kredensial.
- Skenario uji: `Bunga@titikbeli.id`, `  BUNGA@titikbeli.id `, `bunga@titikbeli.id`.
