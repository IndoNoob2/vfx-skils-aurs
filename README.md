# VFX Artist untuk Codex

Paket plugin lokal `vfx-artist-aurs` memakai [manifest Codex](.codex-plugin/plugin.json) dan folder `skills/`. Gunakan root repo ini sebagai sumber plugin saat menambahkannya ke marketplace lokal Codex. Untuk menjalankan perintah, buka workspace ini agar skill bisa mengakses alat, referensi, dan basis pengetahuan.

Buka folder ini di Codex. Gunakan pesan berikut di percakapan baru.

[Laporan instalasi dan uji awal](REPORT.md) memuat hasil studi, cakupan verifikasi dan batas alat. Untuk melihat bukti lokal buka `reference-study/assets/INDEX.md` setelah menjalankan sheet.

```text
$vfx-artist /train-aurs Pelajari referensi baru di vfx-ref, fokus pada gerak partikel.
$vfx-artist /create-aurs Buat Sakura Cosmic Energy Explosion orisinal sebagai aset siap komposit. Periksa render dan perbaiki sampai lolos standar mutu.
```

Bisa juga tulis `/train-aurs` atau `/create-aurs` langsung dalam pesan yang diterima agen. Keduanya adalah rute instruksi proyek. Bila UI menafsirkan slash sebagai perintah bawaan, awali dengan nama skill. Untuk dua mode dalam satu pesan, pelatihan disimpan dan dicek sebelum produksi dimulai. Tanpa perintah, agen memakai maksud brief.

[Instruksi workspace](AGENTS.md) memanggil [skill lokal](skills/vfx-artist/SKILL.md). [Indeks](knowledge/INDEX.md) dan [versi](CHANGELOG.md) menjaga kontinuitas antarsesi menggunakan berkas Git lokal. Tidak ada perubahan bobot model. Tidak ada layanan unggah otomatis.

## Alat bantu dari PowerShell

```powershell
.\vfx.ps1 doctor
.\vfx.ps1 check
.\vfx.ps1 /train-aurs .\vfx-ref
.\vfx.ps1 sheet REF-001 --n 12 --events 2
.\vfx.ps1 search 'petir organik'
.\vfx.ps1 /create-aurs 'gerbang dimensi transparan' --project gerbang
```

Helper inventaris menyimpan metadata. Agen mengikuti [alur belajar](workflows/train.md) untuk melihat gambar dan mengkurasi pengetahuan. Helper produksi mencari modul dan membuat folder versi bila diberi slug. Agen mengikuti [alur produksi](workflows/create.md) untuk mengerjakan, merender dan memeriksa aset. Tanpa slug, /create-aurs di terminal hanya menampilkan saran baca. `index` membangun ulang tiga indeks turunan setelah perubahan yang disengaja.

Python 3.10+ menjalankan `tools/vfx.py` dengan argumen yang sama. Gunakan Python dengan Pillow untuk sheet dan audit, FFmpeg dan FFprobe untuk media. Tidak ada instalasi otomatis. Di mesin ini launcher menemukan Python dari folder pengguna saat alias Windows tidak berfungsi. Jika perlu, jalankan langsung dengan path interpreter. Uji dengan `python -B -X utf8 tests/acceptance.py` dan `python -X utf8 tests/discovery.py` menggunakan interpreter tersebut. Tes kedua membuka server Codex lokal sebentar untuk meminta daftar skill.

## Navigasi

- [Sumber](reference-study/REFERENCE_INDEX.md), [taksonomi](reference-study/REFERENCE_TAXONOMY.md), [perbandingan](reference-study/CROSS_REFERENCE_INSIGHTS.md), [riwayat](reference-study/HISTORY.md)
- [Pemilihan alat](workflows/tools.md), [orisinalitas](workflows/originality.md), [mutu](workflows/quality.md), [uji tiga brief](tests/briefs.md)
- [Format belajar](templates/study.md), [lembar proyek](templates/project.md), [log pengalaman](production/LESSONS.md)

Simpan sumber asli lokal di vfx-ref. Sheet dapat dibuat ulang di reference-study/assets. Simpan hasil di production/projects/slug/v001 dan seterusnya. Git mengabaikan bahan referensi, bukti sampling berukuran besar dan cache. Arsipkan media, dependensi dan master secara terpisah bersama versi proyek sebelum berpindah komputer.
