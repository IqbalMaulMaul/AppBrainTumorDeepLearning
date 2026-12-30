import { chromium } from '@playwright/test'
import fs from 'node:fs/promises'
import path from 'node:path'

const root = path.resolve('..')
const output = path.join(root, 'evidence/video')
await fs.mkdir(output, { recursive: true })
const browser = await chromium.launch({ channel: 'chrome', headless: true })
const context = await browser.newContext({ viewport: { width: 1440, height: 1080 }, recordVideo: { dir: output, size: { width: 1440, height: 1080 } } })
const page = await context.newPage()
const start = Date.now()
const timeline = []
const pause = async (label, seconds) => {
  timeline.push({ at_seconds: Math.round((Date.now() - start) / 1000), label })
  console.log(label)
  await page.waitForTimeout(seconds * 1000)
}
const run = async (mode) => {
  await page.getByRole('radio', { name: new RegExp(mode) }).check()
  const response = page.waitForResponse(r => /\/api\/v1\/(predict|compare)$/.test(r.url()))
  await page.getByRole('button', { name: 'Analisis Gambar', exact: true }).click()
  if (mode === 'Compare') {
    await page.getByText('Model sedang memproses citra').screenshot({ path: path.join(root, 'evidence/screenshots/processing.png') })
  }
  const result = await response
  if (result.status() !== 200) throw new Error(await result.text())
  await page.getByRole('article').first().waitFor()
}

try {
  await page.goto('http://127.0.0.1:5173')
  await page.getByRole('status').filter({ hasText: '2/2 model siap' }).waitFor()
  await pause('Pembukaan: prototipe akademik, privasi lokal, dan status model', 10)
  await page.getByRole('button', { name: 'Pilih MRI A' }).click()
  await page.getByAltText('Pratinjau citra MRI yang dipilih').waitFor()
  await pause('Input MRI A dan pilihan model ViT', 10)
  await run('ViT')
  await pause('Output aktual ViT: kelas, empat skor, dan durasi', 15)
  await run('Compare')
  await page.getByRole('heading', { name: 'Hasil klasifikasi' }).scrollIntoViewIfNeeded()
  await pause('Perbandingan aktual ViT dan CNN pada MRI A', 15)
  await page.getByRole('button', { name: 'Pilih MRI B' }).click()
  await page.getByText('sample_pituitary.jpg', { exact: true }).waitFor()
  await run('CNN')
  await pause('Input berbeda MRI B dan output aktual CNN', 12)
  await run('Compare')
  await pause('Perbandingan aktual kedua model pada MRI B', 15)
  await page.getByRole('button', { name: 'Lihat riwayat' }).click()
  await pause('Riwayat sesi: hasil tanpa menyimpan gambar', 12)
  await page.getByRole('button', { name: 'Tentang penelitian' }).click()
  await pause('Metrik eksperimen tersimpan dan batas penggunaan', 15)
  await page.getByRole('button', { name: 'Analisis MRI', exact: true }).click()
  await page.getByLabel('Unggah gambar MRI').setInputFiles({ name: 'invalid.txt', mimeType: 'text/plain', buffer: Buffer.from('invalid test file') })
  await page.getByRole('alert').filter({ hasText: 'Format tidak didukung' }).waitFor()
  await pause('Penolakan file invalid dengan pesan yang jelas', 12)
  await page.getByRole('button', { name: 'Pilih MRI B' }).click()
  await run('ViT')
  await pause('Pemulihan setelah error: inferensi tetap berhasil', 10)
  await context.close()
  const video = page.video()
  await video.saveAs(path.join(output, 'video_demo.webm'))
  const original = await video.path()
  if (original !== path.join(output, 'video_demo.webm')) await fs.unlink(original)
  await fs.writeFile(path.join(output, 'timeline.json'), JSON.stringify({ duration_seconds: Math.round((Date.now() - start) / 1000), audio: 'none', timeline }, null, 2))
  console.log('Saved real browser demo:', path.join(output, 'video_demo.webm'))
} finally {
  await browser.close()
}
