# Frontend React lokal

Node.js 22: jalankan `npm ci` lalu `npm run dev` dari folder ini. Buka http://127.0.0.1:5173 dengan backend aktif di port 8000.

Base URL API: `VITE_API_BASE_URL` dalam `.env.local`. Riwayat hanya di memori React dan hilang saat refresh. Dua gambar uji di `public/demo/` berasal dari berkas pemilik.

`npm run build`: TypeScript dan build ke `dist/`. `npm run test:e2e`: Chrome headless ketika kedua server aktif. `node scripts/check-layout.mjs`: tujuh viewport. Selengkapnya ada di README root.
