import { useEffect, useRef, useState } from 'react'
import { Activity, ArrowRight, BrainCircuit, Check, CircleHelp, FileImage, FlaskConical, History, ImagePlus, Layers3, LoaderCircle, LockKeyhole, RotateCcw, ShieldCheck, Upload, X } from 'lucide-react'
import { analyze, getHealth } from './services/api'
import type { Health, HistoryEntry, Mode, Results } from './types/api'
import { PredictionResult } from './components/PredictionResult'
import { SessionHistory } from './components/SessionHistory'

const DISCLAIMER = 'Prototipe akademik untuk klasifikasi citra pada dataset penelitian; bukan alat diagnosis klinis.'
const MODES: { id: Mode; name: string; description: string }[] = [
  { id: 'vit', name: 'ViT', description: 'Model utama' },
  { id: 'cnn', name: 'CNN', description: 'Model baseline' },
  { id: 'compare', name: 'Compare', description: 'Kedua model' },
]

export default function App() {
  const [page, setPage] = useState<'analysis' | 'history' | 'about'>('analysis')
  const [health, setHealth] = useState<Health | null>(null)
  const [connectionError, setConnectionError] = useState('')
  const [file, setFile] = useState<File | null>(null)
  const [preview, setPreview] = useState('')
  const [mode, setMode] = useState<Mode>('vit')
  const [results, setResults] = useState<Results | null>(null)
  const [history, setHistory] = useState<HistoryEntry[]>([])
  const [error, setError] = useState('')
  const [busy, setBusy] = useState(false)
  const [dragging, setDragging] = useState(false)
  const [sampleLoading, setSampleLoading] = useState(false)
  const inputRef = useRef<HTMLInputElement>(null)
  const resultRef = useRef<HTMLDivElement>(null)
  const maxMB = health?.max_upload_mb ?? 10
  const ready = !!health && (mode === 'compare' ? health.models.cnn.loaded && health.models.vit.loaded : health.models[mode].loaded)
  const locked = busy || sampleLoading

  async function checkHealth() {
    try { setHealth(await getHealth()); setConnectionError('') }
    catch (cause) { setHealth(null); setConnectionError(cause instanceof Error ? cause.message : 'Backend tidak tersedia.') }
  }

  useEffect(() => {
    let alive = true
    async function refresh() {
      try { const data = await getHealth(); if (alive) { setHealth(data); setConnectionError('') } }
      catch (cause) { if (alive) { setHealth(null); setConnectionError(cause instanceof Error ? cause.message : 'Backend tidak tersedia.') } }
    }
    void refresh()
    const timer = window.setInterval(refresh, 15_000)
    return () => { alive = false; window.clearInterval(timer) }
  }, [])

  useEffect(() => {
    if (!file) { setPreview(''); return }
    const url = URL.createObjectURL(file)
    setPreview(url)
    return () => URL.revokeObjectURL(url)
  }, [file])

  async function selectFile(next: File) {
    setResults(null)
    setError('')
    setFile(null)
    if (!/\.(jpe?g|png)$/i.test(next.name) || !['image/jpeg', 'image/png'].includes(next.type)) {
      setError('Format tidak didukung. Gunakan gambar JPG, JPEG, atau PNG.'); return
    }
    if (next.size > maxMB * 1024 * 1024) { setError(`Ukuran gambar maksimal ${maxMB} MB.`); return }
    if (next.size === 0) { setError('File gambar kosong. Pilih gambar lain.'); return }
    const url = URL.createObjectURL(next)
    try {
      const image = new Image()
      image.src = url
      await image.decode()
      if (image.naturalWidth * image.naturalHeight > 16_000_000) throw new Error('Resolusi gambar terlalu besar.')
      setFile(next)
    } catch { setError('Gambar tidak dapat dibaca, rusak, atau resolusinya terlalu besar.') }
    finally { URL.revokeObjectURL(url) }
  }

  async function loadSample(name: string) {
    setSampleLoading(true)
    try {
      const response = await fetch(`/demo/${name}`)
      if (!response.ok) throw new Error('Gambar uji tidak ditemukan.')
      await selectFile(new File([await response.blob()], name, { type: 'image/jpeg' }))
    } catch { setError('Gambar uji tidak dapat dimuat. Pilih file dari komputer.') }
    finally { setSampleLoading(false) }
  }

  async function submit() {
    if (!file || !ready || locked) return
    setBusy(true); setError(''); setResults(null)
    try {
      const data = await analyze(file, mode)
      setResults(data)
      setHistory(previous => [{ id: crypto.randomUUID(), timestamp: new Date().toISOString(), mode, results: data }, ...previous].slice(0, 20))
      window.setTimeout(() => resultRef.current?.focus(), 0)
    } catch (cause) { setError(cause instanceof Error ? cause.message : 'Analisis gagal. Coba lagi.'); void checkHealth() }
    finally { setBusy(false) }
  }

  return <div className="app-shell">
    <a className="skip-link" href="#main">Lewati ke konten utama</a>
    <aside className="sidebar">
      <a className="brand" href="#main" onClick={() => setPage('analysis')}><span className="brand-symbol"><BrainCircuit size={25} aria-hidden="true" /></span><span>BrainTumor<span className="brand-ai"> AI</span><small>Ruang kerja penelitian</small></span></a>
      <div className="sidebar-label">Workspace</div>
      <nav aria-label="Navigasi utama">
        <button className={page === 'analysis' ? 'active' : ''} aria-current={page === 'analysis' ? 'page' : undefined} onClick={() => setPage('analysis')}><Activity size={19} aria-hidden="true" />Analisis MRI<ArrowRight className="nav-arrow" size={15} aria-hidden="true" /></button>
        <button className={page === 'history' ? 'active' : ''} aria-current={page === 'history' ? 'page' : undefined} onClick={() => setPage('history')}><History size={19} aria-hidden="true" />Riwayat sesi<span className="count">{history.length}</span></button>
        <button className={page === 'about' ? 'active' : ''} aria-current={page === 'about' ? 'page' : undefined} onClick={() => setPage('about')}><FlaskConical size={19} aria-hidden="true" />Tentang penelitian</button>
      </nav>
      <div className="sidebar-bottom"><div className="privacy-mark"><LockKeyhole size={17} aria-hidden="true" /><strong>Berjalan di komputer Anda</strong></div><p>Gambar diproses sementara.<br />Tanpa penyimpanan permanen.</p><div className="version"><span>Prototipe akademik</span><span>v1.0</span></div></div>
    </aside>

    <div className="main-shell">
      <header className="topbar"><div className="breadcrumb">Workspace<span>/</span><strong>{page === 'analysis' ? 'Analisis MRI' : page === 'history' ? 'Riwayat sesi' : 'Penelitian'}</strong></div><div className={`connection ${health?.status === 'ok' ? 'connected' : ''}`} role="status"><span className="status-dot" />{health ? `${Object.values(health.models).filter(model => model.loaded).length}/2 model siap · ${health.device.toUpperCase()}` : 'Backend belum terhubung'}</div></header>
      <main id="main">
        <div className="page-heading"><div><div className="eyebrow"><span className="tiny-line" />Deep learning · MRI otak</div><h1>{page === 'analysis' ? 'Klasifikasi citra MRI otak' : page === 'history' ? 'Riwayat analisis Anda' : 'Dua pendekatan, satu penelitian'}</h1><p>{page === 'analysis' ? 'Unggah satu citra, jalankan model, lalu bandingkan empat skor kelas.' : page === 'history' ? 'Maksimal 20 hasil terakhir selama tab ini terbuka. Gambar tidak ikut disimpan.' : 'Custom CNN sebagai baseline dan Vision Transformer sebagai model utama.'}</p></div><span className="research-badge"><FlaskConical size={14} aria-hidden="true" />Untuk penelitian</span></div>

        <div className="disclaimer"><ShieldCheck size={20} aria-hidden="true" /><p>{DISCLAIMER}</p></div>
        {connectionError && <div className="connection-error" role="alert"><span>{connectionError}</span><button className="text-button" onClick={checkHealth}><RotateCcw size={15} aria-hidden="true" />Coba koneksi</button></div>}
        {health?.status === 'degraded' && <div className="connection-error" role="alert">{Object.entries(health.models).filter(([, value]) => !value.loaded).map(([id, value]) => <span key={id}>{id.toUpperCase()}: {value.error}</span>)}</div>}

        <div hidden={page !== 'analysis'}>
          <div className="analysis-grid">
            <section className="panel upload-panel" aria-labelledby="upload-title">
              <div className="panel-head"><div className="step-title"><span className="step">01</span><h2 id="upload-title">Citra masukan</h2></div><span className="small-muted">JPG / PNG</span></div>
              <div className={`dropzone ${dragging ? 'dragging' : ''} ${preview ? 'has-image' : ''}`} onDragOver={event => { event.preventDefault(); if (!locked) setDragging(true) }} onDragLeave={() => setDragging(false)} onDrop={event => { event.preventDefault(); setDragging(false); if (locked) return; if (event.dataTransfer.files.length !== 1) { setError('Pilih satu gambar untuk setiap analisis.'); return } void selectFile(event.dataTransfer.files[0]) }}>
                {preview ? <><img className="mri-preview" src={preview} alt="Pratinjau citra MRI yang dipilih" /><button className="remove-image" aria-label="Hapus gambar" disabled={locked} onClick={() => { setFile(null); setResults(null); setError('') }}><X size={18} aria-hidden="true" /></button><span className="image-tag"><span />Pratinjau RGB</span></> : <div className="upload-prompt"><div className="upload-icon"><ImagePlus size={29} strokeWidth={1.5} aria-hidden="true" /></div><h3>Mulai dengan sebuah citra</h3><p>Tarik gambar MRI ke area ini<br />atau pilih dari komputer Anda.</p><button className="secondary-button" disabled={locked} onClick={() => inputRef.current?.click()}><Upload size={16} aria-hidden="true" />Pilih gambar</button><span className="upload-limit">JPG, JPEG, PNG · Maks. {maxMB} MB</span></div>}
              </div>
              <input ref={inputRef} className="sr-only" aria-label="Unggah gambar MRI" type="file" accept=".jpg,.jpeg,.png,image/jpeg,image/png" disabled={locked} onChange={event => { if (event.target.files?.[0]) void selectFile(event.target.files[0]); event.target.value = '' }} />
              {file && <div className="file-detail"><FileImage size={18} aria-hidden="true" /><span><strong>{file.name}</strong><small>{(file.size / 1024).toFixed(1)} KB · Siap dianalisis</small></span><button className="text-button" disabled={locked} onClick={() => inputRef.current?.click()}>Ganti gambar</button></div>}
              <div className="samples"><span>Atau gunakan gambar uji</span><div><button disabled={locked} onClick={() => loadSample('sample_glioma.jpg')}>Pilih MRI A<ArrowRight size={14} aria-hidden="true" /></button><button disabled={locked} onClick={() => loadSample('sample_pituitary.jpg')}>Pilih MRI B<ArrowRight size={14} aria-hidden="true" /></button></div></div>
              <p className="privacy-note"><LockKeyhole size={13} aria-hidden="true" />Hanya citra MRI 2D tanpa identitas pasien.</p>
            </section>

            <div className="analysis-right">
              <section className="panel model-panel" aria-labelledby="model-title"><div className="panel-head"><div className="step-title"><span className="step">02</span><h2 id="model-title">Model analisis</h2></div><Layers3 size={18} className="muted-icon" aria-hidden="true" /></div>
                <fieldset disabled={locked}><legend className="sr-only">Pilih model analisis</legend><div className="mode-options">{MODES.map(option => <label key={option.id} className={`mode-option ${mode === option.id ? 'selected' : ''}`}><input type="radio" name="mode" value={option.id} checked={mode === option.id} onChange={() => { setMode(option.id); setResults(null); setError('') }} /><span className="mode-label">{option.name}<span className="radio-mark">{mode === option.id && <Check size={11} aria-hidden="true" />}</span></span><span>{option.description}</span></label>)}</div></fieldset>
                <div className="model-foot"><span>{mode === 'compare' ? 'Satu gambar diproses oleh CNN dan ViT.' : mode === 'vit' ? 'ViT base · encoder dibekukan · 4 kelas' : 'Custom CNN · 4 blok konvolusi · 4 kelas'}</span></div>
                <button className="primary-button" disabled={!file || !ready || locked} onClick={submit}>{busy ? <><LoaderCircle size={18} className="spin" aria-hidden="true" />Menganalisis gambar…</> : <><Activity size={18} aria-hidden="true" />Analisis Gambar<ArrowRight size={18} className="button-arrow" aria-hidden="true" /></>}</button>
                {error && <p className="form-error" role="alert">{error}</p>}
              </section>

              <section className="panel results-panel" aria-labelledby="result-title" aria-busy={busy}><div className="panel-head"><div className="step-title"><span className="step">03</span><h2 id="result-title">Hasil klasifikasi</h2></div><span className={`result-state ${results ? 'done' : ''}`}>{busy ? 'Memproses' : results ? 'Selesai' : 'Menunggu input'}</span></div>
                <div ref={resultRef} tabIndex={-1} className="result-content" aria-live="polite">
                  {busy ? <div className="results-empty loading-state"><LoaderCircle className="spin" size={32} aria-hidden="true" /><h3>Model sedang memproses citra</h3><p>Preprocessing → inferensi → skor kelas.<br />Hasil akan muncul setelah proses selesai.</p></div> : results ? <><div className={`prediction-grid ${Object.keys(results).length === 2 ? 'compare-grid' : ''}`}>{Object.values(results).map(result => <PredictionResult result={result} key={result.model} />)}</div><p className="score-note">Skor keluaran model, bukan probabilitas klinis terkalibrasi. {DISCLAIMER}</p></> : <div className="results-empty"><span className="empty-result-icon"><Activity size={30} strokeWidth={1.3} aria-hidden="true" /></span><h3>Hasil analisis akan muncul di sini</h3><p>Pilih citra dan model, lalu tekan<br /><strong>Analisis Gambar</strong> untuk memulai.</p><div className="class-chips"><span>Glioma</span><span>Meningioma</span><span>No Tumor</span><span>Pituitary</span></div></div>}
                </div>
              </section>
            </div>
          </div>
          <div className="session-summary"><span><History size={16} aria-hidden="true" />{history.length} analisis pada sesi ini</span><button className="text-button" onClick={() => setPage('history')}>Lihat riwayat<ArrowRight size={14} aria-hidden="true" /></button></div>
        </div>

        {page === 'history' && <SessionHistory entries={history} onClear={() => setHistory([])} />}
        {page === 'about' && <section className="panel about-panel"><div className="panel-head"><h2>Penelitian CNN vs. ViT</h2><FlaskConical size={22} aria-hidden="true" /></div><p>Eksperimen menggunakan dataset Brain Tumor MRI dengan empat kelas, 4.343 citra training, 1.086 validation, dan 1.584 testing setelah pembersihan serta pembagian data.</p><div className="research-metrics"><div><span>Custom CNN</span><strong>71,02<small>%</small></strong><p>Akurasi pada test set penelitian</p></div><div><span>Pretrained ViT</span><strong>83,78<small>%</small></strong><p>Akurasi pada test set penelitian</p></div></div><p>Angka di atas berasal dari hasil notebook, bukan pengukuran akurasi aplikasi pada gambar unggahan. Penelitian menggunakan satu seed/configuration; hasil tidak membuktikan superioritas universal atau validitas klinis.</p><div className="about-note"><CircleHelp size={20} aria-hidden="true" /><p>Citra apa pun yang dapat dibaca akan memperoleh skor kelas. Model tidak memverifikasi bahwa gambar benar-benar MRI otak dan tidak menunjukkan lokasi tumor.</p></div><p className="small-muted">Sumber: notebook dan metadata eksperimen yang disertakan dalam folder research/. Seluruh inferensi berjalan lokal menggunakan checkpoint asli.</p></section>}
        <footer className="app-footer"><span>BrainTumor AI <span> / </span> Proyek akhir Deep Learning</span><span><span className="status-dot" />Lokal · Tanpa database</span></footer>
      </main>
    </div>
  </div>
}
