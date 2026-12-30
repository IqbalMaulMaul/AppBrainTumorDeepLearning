import { ArrowUpRight, Clock3 } from 'lucide-react'
import type { Prediction } from '../types/api'

export function PredictionResult({ result }: { result: Prediction }) {
  const winningScore = result.scores.find(score => score.class === result.predicted_class)!.score
  return <article className="prediction" aria-label={`Hasil ${result.model === 'vit' ? 'ViT' : 'CNN'}`}>
    <div className="result-top"><span className="model-name">{result.model === 'vit' ? 'Vision Transformer' : 'Custom CNN'}</span><ArrowUpRight size={18} aria-hidden="true" /></div>
    <p className="result-caption">Kelas keluaran model</p>
    <div className="winner"><h3>{result.display_label}</h3><span>{(winningScore * 100).toFixed(2)}<small>%</small></span></div>
    <div className="score-list">{result.scores.map(score => <div className={`score-row ${score.class === result.predicted_class ? 'highest' : ''}`} key={score.class}>
      <div className="score-label"><span>{score.label}</span><strong>{(score.score * 100).toFixed(2)}%</strong></div>
      <div className="score-track" role="meter" aria-label={`Skor ${score.label}`} aria-valuenow={score.score * 100} aria-valuemin={0} aria-valuemax={100}><span style={{ transform: `scaleX(${score.score})` }} /></div>
    </div>)}</div>
    <div className="duration"><Clock3 size={14} aria-hidden="true" /><span>Inferensi {result.inference_ms.toFixed(1)} ms</span></div>
  </article>
}
