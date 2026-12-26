# VFX Artist 1.1.0 · Laporan instalasi dan pelatihan

25 Desember 2026 · F:\vfx-skils-aurs · Codex Desktop 0.180.0

## Hasil

Skill lokal [vfx-artist](skills/vfx-artist/SKILL.md) aktif pada cakupan repo. [AGENTS.md](AGENTS.md) menghubungkan permintaan percakapan dengan dua alur. Satu agen bisa menangani arahan visual, pelaksanaan teknis dan penilaian mutu secara berurutan. Instalasi 1.0.0 disimpan lebih dahulu di Git lokal pada 145a426. Pengguna menyetujui /train-aurs sebagai operasi terpisah. Semua kegiatan berfokus pada gambar.

## Struktur workspace

```text
F:\vfx-skils-aurs
├── skills/vfx-artist/
│   ├── SKILL.md
│   └── agents/openai.yaml
├── AGENTS.md · README.md · REPORT.md · CHANGELOG.md
├── vfx.ps1 · .gitignore
├── knowledge/
│   ├── INDEX.md · taxonomy.json
│   ├── general/          10 modul prinsip umum
│   └── learned/           7 modul dengan referensi
├── reference-study/
│   ├── REFERENCE_INDEX.md · REFERENCE_TAXONOMY.md
│   ├── CROSS_REFERENCE_INSIGHTS.md · HISTORY.md · catalog.json
│   ├── videos/           REF-001.md hingga REF-013.md
│   └── assets/           INDEX.md dan 28 lembar lokal
├── workflows/            train, create, tools, originality, quality
├── templates/            project.md, study.md
├── tools/                vfx.py, media.py, library.py, render_blender.py
├── tests/                acceptance.py, discovery.py, blender_fixture.py, briefs.md
├── production/
│   └── LESSONS.md
├── vfx-ref/              sumber lokal, hanya dibaca
└── .scratch/diagnostic/  uji teknis lokal
```

Saat produksi pertama dijalankan dengan slug, alat membuat `production/projects/<slug>/v001/` dengan lembar proyek serta folder source, assets, cache, previews, renders, passes dan review. Percobaan berikutnya mendapat versi baru. Git mengecualikan bahan asli dan hasil media berukuran besar. Simpan arsip media terpisah bila pindah mesin. Tidak ada unggahan atau instalasi software.

## Cakupan /train-aurs

| Pemeriksaan | Hasil |
|---|---|
| Inventaris | 13 MP4 H.264, 34.755.694 byte, total sekitar 3 menit 24,54 detik |
| Metadata | 12 klip 30 fps, satu klip 24 fps. Orientasi lanskap dan potret. Rentang durasi 7,97–28,80 detik |
| Akses dan decode | 13/13 berhasil, 6.018 frame terbaca, 0 gagal, 0 duplikat identik |
| Inspeksi visual | 13 ikhtisar, 15 lembar tambahan, 455 posisi sampel dengan kemungkinan tumpang tindih. Tidak meninjau setiap frame secara visual |
| Penyimpanan | 13 analisis individual, 7 modul baru, riwayat, perbandingan lintas sumber, tag dan indeks. Pindai ulang mengenali seluruh 13 ID |
| Batas | Beberapa klip berisi tayangan ulang, antarmuka, panel perbandingan atau montase. Akhir REF-013 terpotong. Identitas perangkat lunak, parameter dan metode produksi asli belum terbukti |

Lihat [analisis per ID](reference-study/REFERENCE_INDEX.md), [metadata](reference-study/catalog.json), [riwayat](reference-study/HISTORY.md) dan [perbandingan](reference-study/CROSS_REFERENCE_INSIGHTS.md). Lembar inspeksi lokal dapat dibuka melalui `reference-study/assets/INDEX.md`. Untuk membuat ulang ikhtisar gunakan `.\vfx.ps1 sheet REF-001 --n 14 --events 2 --width 170 --columns 5` dan sesuaikan ID. Rentang rinci dicatat di analisis.

Kategori dominan mencakup energi, ledakan, kosmik, portal, perubahan bentuk, api, tebasan, jejak, serpihan dan cahaya. Tujuh prinsip baru membahas penyempitan sebelum pelepasan, kontras saat benturan, hubungan sumber dan penerima, umur jejak, kedalaman kurva, batas gelap dan hubungan bentuk induk dengan pecahan. Enam memiliki bukti visual berulang, yang terakhir berkeyakinan sedang. Contohnya REF-002 mengecilkan pusat menjelang pelepasan sedangkan REF-005 memadamkan pola sekelilingnya. Kedua pilihan mengurangi persaingan visual. Penafsiran teknis ditandai sebagai usulan yang perlu diuji. Tidak ada pembaruan inti atau keputusan yang masih menunggu persetujuan.

## Kemampuan dan pengendalian mutu

- Agen merumuskan desain, merencanakan gerak per frame, memilih alat serta mengerjakan dan menilai aset menurut brief. Helper Python menangani inventaris, hashing, sampling, pencarian tag dan teks lintas seluruh pustaka, folder versi, ekspor Blender dan audit PNG. Keputusan visual, penulisan studi dan pembuatan scene dilakukan agen. Helper terminal sendiri tidak menghasilkan karya lengkap dari satu kalimat.
- [Orisinalitas](workflows/originality.md) diperiksa sebelum blockout dan pada render akhir. Bandingkan massa tanpa warna, ruang kosong, urutan, waktu, lintasan, bahan, kamera dan distribusi partikel. Sakura harus menghindari baik pusaran hitam yang diberi kelopak maupun reproduksi bunga radial REF-005.
- [Penilaian mutu](workflows/quality.md) memerlukan review gambar dan gerak, uji integrasi, bukti A/B saat revisi dan pemeriksaan teknis. Label siap produksi ditahan bila syarat penting belum terverifikasi. Catatan produksi terpisah dari basis pembelajaran.

## Perangkat yang diperiksa

| Alat | Temuan dan batas |
|---|---|
| Codex CLI/Desktop 0.180.0, Git 2.56.1 | Satu skill aktif cakupan repo melalui skills/list. Riwayat lokal tanpa remote |
| Python 3.15.3, Pillow 13.0.0 | Launcher PowerShell memakai interpreter pengguna karena alias Windows tidak berjalan dalam sandbox. Audit PNG memakai proxy 8-bit |
| FFmpeg dan FFprobe 9.1 | Decode H.264, pembacaan PTS dan ekstraksi sampel berhasil. Encoder PNG, EXR, libx264, prores_ks dan qtrle terdaftar. Video alpha belum diuji di aplikasi penerima |
| Blender 5.3.1 | bpy, EEVEE sebagai default pabrik, add-on Cycles, format PNG dan OpenEXR terdeteksi. Cycles CPU diuji dengan tiga frame. EEVEE, GPU, plugin nonbawaan, cache simulasi dan multipass belum diuji |
| ImageMagick 7.1.2-38 Q16 HDRI | Berhasil membaca kanal EXR diagnostik |
| Perangkat | 12 thread logis, RTX 3050 Laptop 4.096 MiB, driver 610.62. Anggaran VRAM perlu diukur per scene |
| Aplikasi lain | Houdini/hython, UnrealEditor, AfterFX, Nuke, Resolve, Fusion, EmberGen, Godot dan Effekseer tidak ditemukan lewat PATH. Instalasi di lokasi khusus belum dipastikan |

## Hasil penerimaan

| Tes | Status dan bukti |
|---|---|
| A · Struktur | Lulus. Dokumen, tautan lokal, duplikasi persis, identitas dan konsistensi indeks diperiksa otomatis |
| B · Kegunaan | Lulus pada tingkat instruksi. [Tiga simulasi](tests/briefs.md) memuat konsep, fase, alat, lapisan, risiko, uji dan keluaran. Peninjau terpisah menguji rencana petir dalam mode baca saja. Ketiga brief tidak dirender |
| C · Orisinalitas | Lulus pada skenario desain. Kontrol negatif lubang hitam merah muda ditolak. Solusi dahan asimetris dan retak lateral dibedakan dari REF-002 dan REF-005. Perbandingan render final tetap wajib untuk produksi mendatang |
| D · Mutu | Lulus untuk alur dan uji teknis terbatas. Urutan PNG dengan gap atau alpha sepenuhnya opak ditolak. Uji Blender A/B di bawah memperlihatkan revisi dari inspeksi nyata |
| E · Konteks | Lulus. Maksimal empat saran tiap kelompok, tanpa perlu membuka analisis video otomatis. Spesifikasi keluaran dipisahkan saat mencari konsep. Perintah search dapat memperluas cakupan |
| F · Integrasi | Lulus. quick_validate.py berhasil. Codex skills/list menemukan satu vfx-artist aktif pada jalur repo. Kedua rute dijalankan secara lokal. Menu slash bawaan dan pemilihan otomatis pada semua variasi bahasa tidak diuji |

Suite [acceptance.py](tests/acceptance.py) terdiri dari lima tes. Kasus awal gambar rusak lolos FFprobe dengan dimensi nol. Pemeriksa diperbaiki dan pengujian ulang berhasil. Uji sementara juga memeriksa duplikasi, referensi teknik yang hilang, indeks kedaluwarsa, penolakan slug di luar folder dan dua versi tanpa perubahan pengetahuan.

## Uji render sintetis

Objek uji kubus pabrik Blender, Cycles CPU, 320×180, 24 fps, f1–3. PNG terbaca sebagai rgba64be dan EXR sebagai gbrapf16le. Untuk versi A, bbox alpha f3 berakhir di y=180. Bukti hitam, putih dan matte memperlihatkan objek mencapai tepi bawah. Versi B mengecilkan objek ke 72% pada kamera dan gerak yang sama. Batas bawah menjadi y=160 dan seluruh frame bebas kontak tepi. Bukti lokal ada di `.scratch/diagnostic/review/`. Ini tes jalur ekspor, tidak menilai kualitas efek artistik atau kompatibilitas EXR pada compositor tujuan.

Untuk mengulang, jalankan Blender dari root dengan `-b --factory-startup --python-exit-code 1 --python tests/blender_fixture.py --python tools/render_blender.py -- --out .scratch/retest/rgba --format PNG` ke direktori kosong. Variabel proses VFX_TEST_EDGE bernilai 1 mereproduksi versi A. Gunakan `.\vfx.ps1 audit .scratch/retest/rgba --count 3 --size 320x180 --fps 24 --alpha` lalu lihat hasilnya. Rincian pemakaian scene ada di [panduan alat](workflows/tools.md).

## Cara memanggil

Buka percakapan baru di workspace ini. Awalan skill menghindari benturan dengan menu perintah klien. Dua rute ini diterjemahkan oleh instruksi agen. Tidak ada modifikasi global Codex.

```text
$vfx-artist /train-aurs Pelajari video baru di vfx-ref, fokus pada ritme dan jejak.
$vfx-artist /create-aurs Create a Sakura Cosmic Energy Explosion VFX. Design an original visual identity, produce a compositing-ready asset, inspect the render, and refine it to the quality standard.
```

Panduan singkat tersedia di [README](README.md).
