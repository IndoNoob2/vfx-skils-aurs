# Pencahayaan dan kestabilan render
Tags: lighting render smoke energy fire

Kunci exposure dan transform tampilan saat membandingkan versi. Buat sumber utama menjelaskan volume, isi lembut menjaga sisi gelap dan cahaya pantul mengikat efek ke lokasi. Cocokkan arah, jatuh cahaya dan durasi pantulan dengan sumber bergerak. Jika shader emisi tidak menerangi lingkungan pada mesin terpilih, uji lampu pengganti dengan kurva energi yang sama dan periksa penggandaan.

- Gunakan kartu bayang atau objek penerima untuk memeriksa kontak, penutupan dan skala. Pada volume, cek siluet dengan backlight, lalu kurangi densitas atau jarak langkah jika batas menghilang atau berlapis. Bandingkan hasil setengah langkah pada crop.
- Pisahkan pancaran tajam dari glare atau bloom yang diblur. Bandingkan sebelum dan sesudah pada nilai tampilan tetap. Jika bagian inti menjadi bidang putih luas tanpa variasi, sesuaikan intensitas sumber, kompresi highlight atau radius sebelum menambah saturasi.
- Uji frame gelap, paling terang dan gerak tercepat pada sampling final. Untuk noise di bayang fokus pada distribusi cahaya dan sampel. Untuk flicker cek seed, ketebalan subpiksel, volume, bayangan dan denoiser secara terpisah. Render crop berurutan tanpa denoise sebagai kontrol. Periksa kehilangan garis halus dan ghosting.
- Simpan master linier bila dibutuhkan rentang dinamis. Dokumentasikan primaries, fungsi transfer, view, exposure dan pass. Pastikan pratinjau menerima transform tampilan tepat sekali. AOV data, normal, vektor dan kedalaman tetap sebagai data.
