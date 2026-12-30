# Pemeriksaan antarmuka

Jenis: workspace software akademik lokal. Alur: upload → model → analisis → hasil. Manrope lokal, warna utama teal, latar netral, sidebar desktop, navigasi atas mobile dan ikon Lucide. Tidak ada prediksi buatan atau layanan eksternal.

Prinsip keterbacaan, kontras, keyboard, feedback dan reduced motion mengikuti UI/UX Pro Max dan Design Taste. Pola landing page seperti hero satu layar, CTA pemasaran dan struktur `.wrap` tidak diterapkan karena spesifikasi meminta aplikasi unggah/inferensi.

Checker generik Design Taste menghasilkan 208 FAIL/20 WARN, termasuk aturan landing page tersebut dan kontras label. Kontras yang relevan telah diperbaiki. Hasil generik bukan kelulusan UI. Verifikasi sesuai aplikasi:

- Enam tes browser nyata desktop/mobile tanpa response prediksi mock.
- Tujuh viewport: 1440×1000, 1024×768, 820×1180, 768×1024, 390×844, 375×812, 844×390.
- Tidak ada overflow horizontal atau kontras teks di bawah 4,5:1 (3:1 teks besar) pada halaman awal dalam pemeriksaan DOM. Ini bukan audit aksesibilitas menyeluruh semua state.
- Skip link fokus keyboard dan reduced motion (transition 0s) lolos.
- Screenshot input/proses/hasil/error disimpan; keluaran desktop dan mobile ditinjau visual.
- Build TypeScript/Vite berhasil; JS produksi sekitar 246 KB, 77 KB gzip. Checkpoint tidak dimasukkan ke frontend.

Bukti: `evidence/test_results/browser_tests.json`, `layout_checks.json` dan screenshot. Pembaca layar/perangkat mobile fisik belum diuji.
