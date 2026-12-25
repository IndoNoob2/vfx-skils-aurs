# Sistem prosedural yang bisa diarahkan
Tags: procedural portal transformation motion distortion particle

Pisahkan kendali artis dari detail. Urutan node yang berguna ialah kurva pengarah → jarak sepanjang kurva → kerangka lokal → deformasi primer → pencabangan → atribut bahan → instance. Simpan koordinat istirahat, ID, umur, ketebalan dan kecepatan untuk shading. Sediakan kontrol terpisah untuk durasi, luas, laju rambat, arah, skala gangguan, seed dan batas jumlah.

- Sampel ulang menurut panjang sebelum memutar normal. Gunakan kerangka yang diteruskan dari sampel sebelumnya agar penampang tidak berbalik saat kurva melurus. Pada jalur tertutup distribusikan koreksi puntir sepanjang loop.
- Untuk bukaan tak beraturan gunakan medan jarak bertanda d dan pita halus di sekitar d=0. Kendalikan kemajuan melalui ambang waktu, tambah displacement kecil sepanjang normal. Clamp agar lubang kecil tidak bergetar saat mengecil. Periksa tepi pada resolusi akhir.
- Pilih noise ruang lokal untuk tekstur yang ikut bahan, ruang dunia untuk benda melewati angin. Evolusikan koordinat waktu secara kontinu. Tambah oktaf hanya bila panjang gelombang masih terbaca. Noise bebas tiap frame cocok hanya untuk diskontinuitas yang disengaja.
- Jika butuh memori gerak gunakan keadaan waktu sebelumnya dan integrasikan pada langkah tetap. Jika setiap frame bisa dihitung dari waktu absolut, pilih bentuk analitik agar scrub dan render terpisah deterministik. Bandingkan frame yang dicapai melalui playback dan lompatan langsung.
