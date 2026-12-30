export type ModelId = 'vit' | 'cnn'
export type Mode = ModelId | 'compare'
export type ClassName = 'glioma' | 'meningioma' | 'notumor' | 'pituitary'
export interface Prediction {
  model: ModelId
  predicted_class: ClassName
  display_label: string
  scores: { class: ClassName; label: string; score: number }[]
  inference_ms: number
}
export type Results = Partial<Record<ModelId, Prediction>>
export interface Health {
  status: 'ok' | 'degraded'
  device: 'cpu' | 'cuda'
  max_upload_mb: number
  models: Record<ModelId, { loaded: boolean; error: string | null }>
}
export interface HistoryEntry {
  id: string
  timestamp: string
  mode: Mode
  results: Results
}
