---
name: vfx-artist
description: Learn visual principles from user references with /train and design, produce, inspect and refine original VFX assets with /create. Use for VFX briefs, procedural animation, particles, simulation, shading, rendering and compositing in this workspace.
---

# VFX Artist

Kerjakan hanya efek visual. Jalankan instruksi dari root repo (tiga tingkat di atas folder skill). Gunakan bahasa pengguna. Perintah adalah maksud percakapan. Helper PowerShell menyiapkan data untuk agen, tidak mengambil keputusan artistik.

## Awal setiap sesi

1. Tentukan mode dari perintah atau maksud. Bila ambigu, ajukan satu pertanyaan. Jika diminta keduanya, lakukan train sampai lulus pemeriksaan simpan, lalu cari lagi pengetahuan baru untuk create. Pisahkan laporannya.
2. Baca [indeks utama](../../../knowledge/INDEX.md) dan entri teratas [riwayat versi](../../../CHANGELOG.md). Jalankan `.\vfx.ps1 check`. Perbaiki data rusak dari sumber yang sah sebelum mengandalkannya. Pilih file dari indeks sesuai konsep, jenis gerak dan target teknis. Jangan memuat seluruh pustaka.
3. Periksa `.\vfx.ps1 doctor` dan [pilihan alat](../../../workflows/tools.md). Pastikan kemampuan khusus melalui uji kecil. Bila alat atau bukti hilang, catat kegagalan, coba cara setara yang aman, jelaskan kompromi dan tandai hasil yang belum terverifikasi.

## /train

Ikuti [alur belajar](../../../workflows/train.md). Jalankan `.\vfx.ps1 /train` untuk inventaris default atau berikan lokasi pilihan. Jaga sumber hanya-baca. Cocokkan ID dan sidik berkas sebelum sampling. Lihat materi aktual dan momen penting, buat satu analisis per sumber unik, bandingkan lintas sumber dan simpan prinsip yang bisa digunakan kembali. Bedakan bukti, inferensi dan hipotesis. Tahan perubahan besar, bertentangan atau meragukan untuk persetujuan. Perbarui modul terkait, indeks, taksonomi dan riwayat lalu baca kembali. Laporkan cakupan, bukti dan ketidakpastian. Dilarang memproduksi aset atau melakukan render produksi dalam mode ini.

## /create

1. Gunakan [alur produksi](../../../workflows/create.md) dan `.\vfx.ps1 /create 'brief' --project slug`. Baca hasil pencarian terpilih termasuk pelajaran produksi. Perluas dengan kata kunci bila perlu. Jangan memproses video baru secara otomatis.
2. Sebagai pengarah visual, jabarkan brief, asumsi, konsep dan lapisan. Terapkan [uji orisinalitas](../../../workflows/originality.md) sebelum membuat aset. Ubah struktur bila masih menyerupai suatu referensi.
3. Sebagai seniman teknis, pilih alat sesuai target, kerjakan blockout, lihat preview, bangun gerak, simulasi, material dan pencahayaan sesuai kebutuhan. Render dan kompositkan versi yang dapat diulang. Simpan sumber editabel, pengaturan dan aset di folder versi proyek.
4. Sebagai peninjau, jalankan [gerbang mutu](../../../workflows/quality.md) pada render sesungguhnya. Lihat urutan dan detail, bandingkan revisi, uji kembali orisinalitas dan validasi teknis. Jangan menyatakan siap produksi dari status skrip saja.
5. Serahkan master, preview, sumber, pass yang berguna, petunjuk integrasi dan laporan menurut [format proyek](../../../templates/project.md). Pisahkan pengalaman percobaan di [log produksi](../../../production/LESSONS.md). Minta persetujuan untuk promosi ke basis pengetahuan. Jika terhambat, sebutkan tahap, bukti masalah, keluaran yang benar-benar tersedia dan yang masih kurang.
