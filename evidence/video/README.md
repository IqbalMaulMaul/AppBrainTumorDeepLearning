# Video demo

`video_demo.mp4`: rekaman browser aktual, 1440 × 1080, 25 fps, durasi media 134,32 detik (2 menit 14 detik), tanpa audio. Sumber: `video_demo.webm`. `timeline.json` mencatat adegan; waktu akhir skrip termasuk finalisasi sehingga sedikit lebih panjang dari durasi media.

Demo: disclaimer/readiness, MRI A dengan ViT dan Compare, MRI B dengan CNN dan Compare, riwayat, metrik penelitian, penolakan file teks, lalu pemulihan dengan inferensi berhasil. Prediksi berasal dari backend lokal dan checkpoint asli.

Untuk merekam ulang saat kedua server aktif:

```powershell
cd frontend
node scripts/record-demo.mjs
cd ..
python -m pip install imageio-ffmpeg==0.6.0
python scripts/convert_demo.py
```

imageio-ffmpeg hanya diperlukan untuk konversi video, bukan aplikasi.
