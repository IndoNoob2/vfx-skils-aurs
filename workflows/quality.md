# Pemeriksaan mutu dan revisi

Gunakan status lulus, revisi, tidak berlaku dengan alasan, atau belum terverifikasi. Rekam versi, frame, latar dan bukti. Script yang selesai, scene yang terbuka dan file yang ada belum cukup untuk menerima karya.

## 1 · Pemeriksaan teknis

- Cocokkan manifest dengan header dan decode, rentang serta jumlah frame inklusif, dimensi, aspek piksel, fps pada sumber waktu, panjang, kanal, bit depth, ruang warna, asosiasi alpha dan format tujuan. Cari frame hilang, berulang, kosong tak disengaja, NaN/Inf pada float, asset path rusak dan cache kedaluwarsa.
- Untuk PNG bernomor berpadding dalam satu folder per pass gunakan contoh `.\vfx.ps1 audit production/projects/demo/v001/renders --count 72 --first 1 --size 1920x1080 --fps 24 --alpha`. Baca ringkasan lalu buka bukti hitam, putih dan matte. Selisih besar dan frame statis pada proxy hanya kandidat inspeksi. FPS di sini deklarasi, cek waktu dalam scene dan preview. Pillow membuat proxy 8-bit, verifikasi master 16-bit atau HDR di aplikasi yang menjaga presisi. Periksa EXR multilayer dalam compositor yang mendukung kanal tersebut.
- Buka frame di `alpha_touches_edge` dan `blank_alpha` secara langsung. Hasil dibatasi pada 24 kandidat pertama per kategori. Tepi tersentuh dapat disengaja untuk berkas yang keluar bingkai. Untuk sprite terisolasi, cek apakah butuh margin lebih besar. Uji master presisi penuh untuk alpha sangat tipis.
- Untuk urutan PNG bertransform tampilan dengan latar preview sudah disiapkan, dari folder versi gunakan `ffmpeg -n -framerate 24 -start_number 1 -i previews/view_%04d.png -an -c:v libx264 -crf 16 -pix_fmt yuv420p previews/review.mp4`. Sesuaikan fps. Verifikasi `ffprobe -v error -count_frames -select_streams v:0 -show_entries stream=nb_read_frames,width,height,avg_frame_rate,pix_fmt,color_space -of json previews/review.mp4`. Preview ini tidak membawa alpha.
- Impor kembali master ke target, kompositkan di hitam, putih, abu-abu, warna jenuh dan plate representatif. Cek fringe pada 100–200%, tepi transparan bergerak, sorotan, halo, kontaminasi dan area terpotong, serta pemisahan pass. Rekonstruksi beauty dari pass yang dijanjikan dan cek difference.

## 2 · Lihat hasil sesungguhnya

| Tes | Syarat penerimaan | Jika gagal |
|---|---|---|
| Thumbnail dan abu-abu | Subjek dan arah terbaca segera, siluet kuat, ruang kosong mendukung komposisi | Kurangi lapisan pesaing atau ubah massa |
| Playback normal, lambat, per frame | Ada perubahan ritme yang bermakna, kontak tepat, follow-through serta gerak berlapis | Perbaiki jarak lintasan dan offset berdasarkan sebab |
| Solo tiap bidang lalu gabungan | Kedalaman dari overlap, skala, pencahayaan dan occlusion meyakinkan | Pisahkan bidang atau perbaiki mask |
| Puncak dengan dan tanpa glow | Detail bahan tetap ada, energi memengaruhi area yang tepat | Kurangi clipping dan sesuaikan jatuh cahaya |
| Tampilan penuh pada perubahan terbesar | Tidak ada noise liar, popping, motif berulang, shimmer, flicker, clipping atau trail putus | Kunci ID, uji sampling, substep, denoise dan shutter secara terpisah |
| Integrasi dan orisinalitas | Tidak ada halo atau kemiripan struktural yang tak disengaja | Benahi alpha atau ulangi desain lalu render |

## 3 · Putuskan dengan bukti

Urutkan masalah yang paling mengubah pembacaan, dimulai dari kegagalan spesifikasi, kemiripan, siluet dan timing. Tulis prediksi, ubah satu penyebab, render B dengan kamera, seed dan waktu pembanding tetap. Lihat A/B pada frame identik dan playback, simpan pilihan serta alasannya. Ulangi sampai semua syarat penting lulus. Jika setelah blockout hasil langsung baik, rekam bukti yang membenarkan penerimaan. Jangan memaksakan perubahan acak.

Bila tidak bisa melihat render, memeriksa gerak, atau menguji target wajib, sebutkan bagian yang belum terverifikasi. Gunakan status preview, parsial atau terhambat sesuai kondisi. Hanya nyatakan siap produksi setelah verifikasi teknis dan visual atas versi final.
