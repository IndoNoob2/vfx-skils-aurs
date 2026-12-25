# Waktu, jarak dan peralihan tenaga
Tags: motion transformation explosion dissipation trail

Gambar grafik posisi ujung terdepan dan luas siluet terhadap waktu. Perubahan jarak antarframe menunjukkan kecepatan. Tandai pose persiapan, keputusan, akibat, dan sisa. Tempatkan jeda sesuai maksud. Ledakan terasa mendadak karena lintasan pendek dan tertekan mendahului pelepasan cepat. Gerak ritual mungkin perlu menahan bentuk puncak lebih lama.

Untuk rentang [a,b], u = clamp((t−a)/(b−a),0,1). Gunakan u² untuk mulai lambat, 1−(1−u)³ untuk lepas lalu melambat, dan u²(3−2u) untuk peralihan diam ke diam. Jangan pasang easing masuk dan keluar pada tabrakan tajam. Pertahankan arah kecepatan pada sambungan yang harus mengalir. Cek overshoot kurva Bézier dengan melacak titik tiap frame.

- Uji ketukan pada fps sasaran. Misalnya kontak dua frame pada 24 fps berlangsung 83 ms. Sesuaikan durasi jika dipindah ke 60 fps, lalu evaluasi lagi.
- Jalankan gelombang sepanjang jarak kurva s dengan waktu datang t₀+s/v. Biarkan ujung lentur tertinggal dan kembali melewati posisi istirahat dengan amplitudo menurun. Ubah kecepatan, arah dan umur menurut massa. Offset acak tanpa kaitan dengan sumber membuat tenaga sulit diikuti.
- Saat hilang, pisahkan hilangnya siluet, cahaya sisa dan runtuhnya detail. Untuk loop, cocokkan nilai dan turunan pada sambungan. Render setengah interval terbuka agar pose akhir tidak diduplikasi. Periksa maju, per frame, dan sambungan beberapa siklus.
