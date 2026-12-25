# Biaya render dan versi
Tags: optimization render procedural particle smoke fluid

Ukur frame terberat dan waktu inisialisasi secara terpisah. Catat RAM, VRAM, waktu, jumlah instance aktif dan cakupan transparansi. Perkirakan ruang master kasar dengan lebar × tinggi × kanal × byte × frame × pass sebelum kompresi. Untuk grid volume penuh, menggandakan resolusi di tiap sumbu menaikkan jumlah voxel delapan kali sebelum tambahan substep.

1. Kunci satu seed, kamera dan frame uji per tahap. Proxy setengah sisi memakai seperempat piksel. Saat menurunkan resolusi, pertahankan waktu, ukuran dunia, arah, dan rasio penampang terhadap bingkai.
2. Identifikasi hambatan. Pakai instance untuk geometri berulang, kurangi lapisan sprite untuk overdraw, perkecil domain volume untuk memori, bake bila simulasi dihitung ulang. Jangan culling objek yang dibutuhkan oleh bayangan, pantulan atau simulasi.
3. Simpan cache menurut versi solver, parameter, seed dan rentang termasuk preroll. Invalidate saat sumber, skala waktu, collider atau resolusi berubah. Uji muat ulang pada frame jauh sebelum antrean penuh. Simpan checkpoint dan render ke urutan agar bisa pulih setelah gagal.
4. Bandingkan versi cepat dengan crop kualitas final pada fitur tipis dan gerak tercepat. Tolak optimasi bila merusak timing, garis, alpha atau kestabilan. Jika VRAM sempit, uji CPU dan bagi pass tanpa memutus interaksi optik penting. Catat pengorbanan dan waktu baru.
