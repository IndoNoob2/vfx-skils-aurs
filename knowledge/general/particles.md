# Emisi dan lintasan partikel
Tags: particle trail motion explosion dissipation procedural

Definisikan peran kelompok sebelum jumlahnya. Gunakan sedikit objek besar sebagai penanda arah, objek menengah untuk volume dan debu untuk skala. Pada emisi kontinu perkiraan populasi stabil adalah laju per detik × umur rata-rata. Kurva jumlah lahir dan umur mengontrol kerapatan secara terpisah. Untuk denyut, hitung integral laju di interval frame agar hasil tidak bergantung fps.

- **Sebaran.** Ambil sampel segitiga berbobot luas, atau radius R√u untuk cakram rata. Acak berdasarkan ID tetap untuk ukuran, rotasi, fase dan umur berkorelasi. Lahirkan di batas yang bergerak bila sumbernya pecah. Hindari distribusi bola seragam jika tenaga diarahkan.
- **Medan.** Mulai dari kecepatan permukaan, normal dan bias sepanjang aliran. Untuk tarik atau tolak, gunakan arah ke pusat dengan jarak minimum serta plafon percepatan agar pusat tidak meledak. Gabungkan komponen tangen lewat perkalian silang sumbu dan radius. Redam dengan exp(−kΔt), tambahkan turbulensi koheren skala besar sebelum detail kecil. Substep bila perpindahan sekali langkah melampaui tebal penghalang.
- **Jejak.** Simpan posisi menurut ID, sampel ulang menurut jarak, putus jejak saat ID mati atau berpindah jauh. Variasikan lebar dan opasitas dengan umur. Jangan hubungkan titik berbeda saat urutan buffer berubah. Cek sudut kamera yang sejajar pita.
- **Biaya.** Gunakan instance dengan beberapa bentuk sumber. Pada GPU ukur piksel transparan yang saling tumpang tindih serta biaya sortir. Pangkas sprite kosong dan jumlah lapisan sebelum mengurangi penanda arah. Periksa sparkling subpiksel, popping saat lahir dan kematian serentak.
