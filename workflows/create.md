# /create-aurs · Dari brief ke aset

## Arah dan perencanaan

1. Tetapkan fungsi efek, subjek atau titik kontak, mood, intensitas, gaya, skala, latar, framing, kamera, durasi, fps, dimensi, kebutuhan loop, warna, alpha, format master serta software penerima. Tanyakan hanya hal yang mengubah produksi secara material. Untuk elemen lepas tanpa spesifikasi, titik awal yang dapat diubah adalah kamera tetap, 1920×1080, 24 fps, 3 detik dan urutan RGBA transparan. Ikuti plate bila tersedia. Nyatakan asumsi.
2. Untuk produksi jalankan `.\vfx.ps1 /create-aurs 'brief' --project slug`. Ini membuat versi berikutnya dan lembar kerja, tanpa render. Untuk simulasi hanya-baca gunakan `.\vfx.ps1 /create-aurs 'judul efek'` tanpa slug. Cari konsep dan kendala teknis secara terpisah. Ikuti saran pencarian integrasi, misalnya `.\vfx.ps1 search 'compositing render'`. Tinjau hasil lintas versi, kartu terkait dan status log eksperimen. Pilih hanya teknik yang mendukung konsep, cocok dengan alat dan memberi manfaat teruji. Jelaskan alasan menolak yang lain.
3. Rumuskan satu aksi utama dan dua konsep berbeda. Tentukan metafora visual, ukuran bentuk primer dan rongga, warna, bahan, susunan bidang, perilaku cahaya, serta ritme. Pecah waktu ke pose dalam satuan frame. Lakukan [uji kemiripan](originality.md).
4. Pisahkan lapisan menurut fungsi. Tulis untuk tiap lapisan tujuan, asal, gaya, arah, onset, umur, kedalaman, hubungan occlusion, campuran, mask dan kontrol. Hilangkan lapisan bila versi tanpa lapisan itu sama terbaca. Pilih [jalur alat](tools.md), uji kemampuan tersulit dan rencanakan pass.

## Pengerjaan

5. Gunakan folder versi baru. Buat sumber editabel di source dan tautan aset relatif. Kunci kamera, skala, frame, seed dan kontrol. Buat blockout murah dengan massa polos, penanda kecepatan dan satu lapisan sekunder. Render rentang lengkap ke previews. Lihat pada kecepatan sasaran dan thumbnail. Jika fokus, arah atau ritme belum jelas, revisi sebelum simulasi mahal.
6. Bangun struktur primer dan respons sekunder. Tentukan distribusi emitter, pewarisan kecepatan, batas gaya, kurva umur, collider, substep, shader dan cahaya. Terapkan hanya yang diperlukan. Bake ke cache versi ini. Periksa awal, puncak dan sisa setiap kali menambahkan lapisan. Buat sakelar solo dan seed yang dapat diulang.
7. Render crop final pada frame tersulit. Uji impor ulang, blur, rentang terang dan alpha. Render master berurutan ke renders, pisahkan pass yang diperlukan ke passes. Gunakan [panduan komposit](../knowledge/general/compositing.md). Simpan material, scene atau generator, pengaturan, dependensi dan cara menghasilkan ulang.
8. Jalankan [pemeriksaan dan revisi](quality.md). Simpan bukti pada review. Ulangi uji orisinalitas. Bila proses gagal, simpan pesan, lokasi, versi, frame terakhir dan langkah reproduksi. Coba pemulihan terarah sebelum menurunkan spesifikasi. Tunjukkan dampak kompromi.
9. Isi lembar proyek dan serahkan master, sumber, pass, preview serta laporan. Rekam hanya pelajaran bernilai di [log terpisah](../production/LESSONS.md) dengan dukungan dan status. Usulkan promosi yang penting untuk disetujui pengguna. Jangan menulis modul inti di tengah percobaan.
