# Format catatan belajar

Gunakan tag persis dari [kamus](../knowledge/taxonomy.json), dipisah spasi. Ganti isian dengan bukti aktual. Hapus bagian yang tidak berlaku dengan menyebut keterbatasan relevan.

## Analisis per sumber

```md
# REF-NNN · nama deskriptif
Tags: motion energy
Inspection: sampled

Berkas, ukuran, format, codec, dimensi, waktu, fps, jumlah frame. Lokasi dan SHA-256 ada di katalog.
Cakupan inspeksi, rentang frame, potongan lain, dugaan varian dan bagian terhalang.

## Observasi
Ringkasan konsep, subjek, bentuk, material tampak, skala, palet, ruang negatif dan fokus.
- waktu atau frame | tahap, perubahan jarak, laju, arah dan hubungan sebab akibat
- waktu atau frame | dampak, respons, akhir dan peralihan
Partikel, kepadatan, sebaran, ukuran, jejak dan umur. Cairan, kontak, deformasi atau turbulensi.
Cahaya, occlusion, blur, pantulan dan tepi. Depan, tengah, latar, masker dan interaksi yang benar-benar terlihat.

## Inferensi dan batas
Kemungkinan implementasi dan alternatif. Hipotesis belum teruji, artefak sumber dan ketidakpastian.

## Transfer
Pelajaran abstrak dan kegunaannya. Ciri khas yang dilarang disalin. Tautkan modul jika sudah dikurasi.
```

## Kartu teknik

Satu prinsip atau keluarga teknik yang terkait per modul. Gunakan nama file ringkas dan stabil. Confidence mengukur dukungan terhadap prinsip visual, bukan kepastian rekonstruksi.

```md
# Nama teknik
Tags: energy motion
Sources: REF-001 REF-002
Confidence: medium

Bukti terikat waktu dan penjelasan prinsip. Mengapa terbaca. Sasaran dan kontraindikasi.
Resep implementasi alternatif, parameter yang dapat diarahkan serta pengaruhnya.
Kegagalan umum, uji mutu, kondisi batas dan apa yang belum diketahui.
```

Gunakan high bila bukti jelas dan berulang pada sumber independen. Gunakan medium untuk bukti terbatas yang tetap dapat diuji. Catat low dan sengketa di analisis sampai diselesaikan.
