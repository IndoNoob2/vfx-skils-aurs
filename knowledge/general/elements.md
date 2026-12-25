# Bahan alam dan simulasi
Tags: elemental fluid smoke fire lightning transformation particle

Pilih simulasi saat benturan, aliran balik, hubungan dengan penghalang atau perubahan topologi menentukan pembacaan. Mulai di unit adegan yang konsisten, pasang collider tertutup dan cek kecepatan sumber sebelum bake. Jika lintasan harus tepat mengikuti pose, pandu medan atau gabungkan kurva terarah dan simulasi lokal.

- **Api dan asap.** Pisahkan bahan bakar, suhu, kecepatan dan densitas optik. Pusat panas memancar, asap yang lebih dingin menyerap dan menghamburkan cahaya. Beri momentum awal dari sumber lalu biarkan daya apung dan entrainment membentuk gulungan. Untuk ledakan cek impuls keluar sebelum naik. Hindari satu tekstur statis yang digeser ke atas.
- **Air.** Tentukan gravitasi, ketebalan lembar dan pecahan menjadi tetes. Tes solver cairan pada collider bergerak dengan substep cukup, pantau volume. Bangun mesh lalu cek siluet pantulan terhadap kartu terang dan gelap. Emit spray dari kelengkungan dan kecepatan relatif. Hilangkan bintik mesh satu frame tanpa meratakan helaian tipis.
- **Angin, debu dan puing.** Angin terbaca pada reaksi benda. Beri jeda sesuai jarak, buat puing berat balistik dan debu mengikuti hambatan udara. Kontak tanah perlu bayangan, pantulan teredam dan tanda gesekan, hindari penetrasi.
- **Es dan pertumbuhan organik.** Jalankan ambang jarak dari benih melalui jaringan bercabang. Ubah kekasaran dan transmisi di belakang ujung. Variasi lokal mengikuti serat atau tegangan. Untuk petir pada medium ini gunakan jalur persisten di [energi](energy.md).
- **Stabilitas.** Bandingkan ukuran sel dengan fitur tertipis, serta perpindahan partikel per langkah dengan ukuran sel. Uji resolusi lebih tinggi pada rentang benturan. Jika timing berubah, koreksi langkah waktu, sumber dan batas domain sebelum menambah detail. Simpan cache baru setiap perubahan solver.
