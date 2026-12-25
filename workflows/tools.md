# Penemuan dan pemilihan alat

Jalankan `.\vfx.ps1 doctor` untuk melihat executable, versi yang aman ditanya, CPU logis, GPU NVIDIA bila tersedia, dan Pillow. Penemuan PATH terbatas. Periksa juga lokasi aplikasi yang diberikan, plugin proyek, izin penggunaan, serta akses CLI dan API dari proses yang akan merender. Gunakan pemeriksaan mesin lokal sebagai prioritas. Hindari instalasi, perubahan preferensi global dan pengiriman media ke luar.

| Kebutuhan penentu | Pilihan jika tersedia | Bukti sebelum memilih |
|---|---|---|
| Kurva, mesh, instance, volume dan AOV | Blender via bpy, Houdini via hython | Versi mesin, node dan plugin, simulasi kecil, hasil RGBA, pemuatan ulang scene |
| Cairan, pyro, cache detail tinggi | Houdini, EmberGen, Blender | Batas domain, VRAM, bake berulang, format volume, waktu frame tersulit |
| Respons interaktif dan anggaran runtime | Niagara, Godot dengan Effekseer bila proyek memakainya | Plugin benar-benar aktif, capture runtime, transparansi dan biaya pada perangkat target |
| Grafis berbasis masker atau lintasan 2D | After Effects, Fusion, Blender atau generator prosedural sesuai target | API, lisensi render, blur dan alpha setelah round trip |
| Integrasi plate, multichannel, deep | Nuke, Fusion atau compositor yang lolos tes kebutuhan | Manajemen warna, data pass, premultiplication, reimport |
| Inspeksi atau penyandian | FFmpeg, FFprobe, ImageMagick, Pillow | Decoder dan encoder aktual, format piksel keluar, jumlah frame, transfer |

Bandingkan dua jalur pada kemampuan visual yang menentukan, kendali waktu, kebutuhan format editabel, kemampuan otomatisasi, waktu iterasi dan memori. Pilih yang paling sederhana yang memenuhi semuanya. Bila target mewajibkan format runtime tertentu, preview offline hanya bukti desain. Jika solver gagal, simpan pesan error, build, frame dan parameter. Uji rentang kecil dengan satu perubahan. Laporkan konsekuensi setiap pengganti.

## Pemeriksaan cepat

- Blender headless memakai executable terdeteksi, `-b --factory-startup --python-exit-code 1 --python script.py`. Cek `bpy.app.version_string`, `bpy.context.scene.render.engine`, daftar add-on dan format saat runtime. Pilih perangkat melalui pengujian adegan, jangan simpulkan dukungan GPU dari nama kartu. Jangan jalankan skrip yang disisipkan ke sumber pengguna.
- FFmpeg memakai `ffmpeg -hide_banner -encoders`, `ffmpeg -hide_banner -h encoder=prores_ks` dan `ffprobe -v error -select_streams v:0 -show_streams -of json file.mov`. Keberadaan encoder belum membuktikan aplikasi tujuan membaca alpha.
- Catat versi dan hasil tes aktual di manifest proyek. Jika tidak ada mesin sesuai, pertahankan brief dan blockout yang jujur tentang batasnya. Jangan menyatakan hasil final.

## Ekspor satu urutan RGBA dari Blender

Gunakan [skrip ekspor](../tools/render_blender.py) untuk scene tepercaya, kamera tunggal dan satu beauty transparan. Siapkan scene, cache dan manajemen warna lebih dulu. Dari root ganti path Blender dan proyek dengan versi aktual. Gunakan folder keluaran kosong yang berbeda untuk setiap percobaan.

```powershell
$blender = 'C:\Program Files\Blender Foundation\Blender 5.3\blender.exe'
& $blender -b --factory-startup --disable-autoexec production/projects/demo/v001/source/scene.blend --python-exit-code 1 --python tools/render_blender.py -- --out production/projects/demo/v001/previews/rgba --format PNG --scale 50 --start 1 --end 72
& $blender -b --factory-startup --disable-autoexec production/projects/demo/v001/source/scene.blend --python-exit-code 1 --python tools/render_blender.py -- --out production/projects/demo/v001/renders --format OPEN_EXR --scale 100
```

Skrip mengaktifkan film transparan, RGBA 16-bit dan penomoran empat digit tanpa menyimpan ulang scene. Rentang dan persentase resolusi mengikuti scene bila tidak diberikan. Untuk multipass, driver berskrip, simpul File Output atau format khusus, periksa konfigurasi proyek dan sesuaikan jalur ekspor. Verifikasi kanal serta alpha di aplikasi tujuan.
