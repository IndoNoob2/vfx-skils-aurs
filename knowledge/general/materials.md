# Permukaan, emisi dan transmisi
Tags: material lighting distortion fluid transformation

Pilih respons utama pada sudut hadap dan sudut singgung. Buat tes wedge parameter pada pencahayaan tetap serta dua latar. Pertahankan variasi bentuk tanpa mengandalkan bloom.

- **Lapisan.** Pisahkan penyerapan badan, lobus refleksi, selaput permukaan dan emisi. Kaitkan roughness dengan ukuran detail, ketebalan dengan transmisi dan umur dengan pijar. Masker yang sama di semua kanal membuat logam, asap dan kaca terasa serupa.
- **Pantulan.** Pada dielektrik Fresnel meningkat di tepi. Perkiraan Schlick F₀+(1−F₀)(1−cos θ)⁵ membantu menguji rim. Jangan menggandakan Fresnel pada shader yang sudah menghitungnya. Kaca membutuhkan objek untuk dipantulkan dan dibiaskan, ketebalan, normal benar serta arah muka yang konsisten.
- **Tembus cahaya.** Bedakan cakupan alpha dengan transmisi optik. Untuk efek bawah permukaan, atur panjang hambur terhadap tebal objek dan cek lampu belakang pada bagian tipis. Untuk volume gunakan transmitansi exp(−σd) sebagai uji kepadatan. Jangan menumpuk kartu putih transparan untuk objek yang harus menghalangi cahaya di dalamnya.
- **Animasi.** Jalankan fase shader menurut umur dan jarak lokal, tambahkan variasi stabil per instance. Periksa normal saat deformasi besar, batas UV dan perubahan exposure. Kirim kontribusi pancaran secara terpisah bila integrator memerlukan kontrol.
