# Komposit dan integrasi tepi
Tags: compositing render distortion material

Sepakati ruang kerja linier dengan penerima. Untuk RGB straight S dan cakupan a, RGB premultiplied P=aS. Operasi over memakai Pout=Pdepan+(1−adepan)Pbelakang dan aout=adepan+(1−adepan)abelakang. Uji putih 50% di atas hitam memberi 0,5 linier. Nilai 0,25 menandakan kemungkinan perkalian dua kali.

- Identifikasi asosiasi alpha dari ekspor dan tes round trip. Sebelum koreksi warna nonlinier pada RGB terasosiasi, unpremultiply hanya di atas ambang aman, tangani a mendekati nol, lalu asosiasikan lagi sebelum filter spasial. Jangan membagi glow aditif pada alpha nol.
- Susun latar terdistorsi → massa belakang → holdout subjek → inti → elemen depan → kontribusi cahaya. Gunakan over untuk cakupan, tambah linier untuk pancaran yang disepakati dan mask untuk pembatas. Jangan menambahkan pass yang sudah termasuk beauty tanpa menguranginya dahulu.
- Kirim displacement dengan definisi titik netral, skala piksel atau UV, arah Y, batas dan overscan. Z tunggal dapat gagal pada transparansi bertumpuk. Gunakan pembagian depan/belakang dan matte bila batas kedalaman bergetar.
- Untuk plate cocokkan perspektif, tracking, arah cahaya, blur gerak dan fokus. Bila bekerja di ruang tanpa distorsi lensa, terapkan distorsi balik dan grain pada akhir. Uji tepi pada putih, hitam, warna jenuh dan plate. Halo hitam atau putih menunjukkan potensi kesalahan asosiasi, kontaminasi latar atau filter RGB tanpa padding.
