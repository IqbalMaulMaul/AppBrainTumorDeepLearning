import { Clock3, Trash2 } from 'lucide-react'
import type { HistoryEntry } from '../types/api'

export function SessionHistory({ entries, onClear }: { entries: HistoryEntry[]; onClear: () => void }) {
  return <section className="panel history-panel" aria-labelledby="history-title">
    <div className="panel-head"><div><span className="eyebrow">Selama tab terbuka</span><h2 id="history-title">Riwayat sesi</h2></div>{entries.length > 0 && <button className="text-button" onClick={onClear}><Trash2 size={16} aria-hidden="true" />Hapus riwayat</button>}</div>
    {entries.length === 0 ? <div className="empty-history"><Clock3 size={28} aria-hidden="true" /><p>Belum ada analisis di sesi ini.</p><span>Hasil analisis akan muncul di sini. Gambar tidak disimpan.</span></div> : <div className="table-scroll"><table><thead><tr><th scope="col">Waktu</th><th scope="col">Model</th><th scope="col">Kelas keluaran</th><th scope="col">Waktu inferensi</th></tr></thead><tbody>{entries.map(entry => <tr key={entry.id}><td>{new Date(entry.timestamp).toLocaleTimeString('id-ID', { hour: '2-digit', minute: '2-digit', second: '2-digit' })}</td><td>{entry.mode === 'compare' ? 'ViT + CNN' : entry.mode.toUpperCase()}</td><td>{Object.values(entry.results).map(result => <span className="history-class" key={result.model}>{entry.mode === 'compare' && `${result.model.toUpperCase()}: `}{result.display_label}</span>)}</td><td>{Object.values(entry.results).reduce((total, result) => total + result.inference_ms, 0).toFixed(1)} ms</td></tr>)}</tbody></table></div>}
  </section>
}
