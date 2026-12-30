import type { Health, Mode, Prediction, Results } from '../types/api'

const BASE_URL = (import.meta.env.VITE_API_BASE_URL || 'http://127.0.0.1:8000').replace(/\/$/, '')

async function request<T>(path: string, options: RequestInit = {}, timeout = 120_000): Promise<T> {
  const controller = new AbortController()
  const timer = window.setTimeout(() => controller.abort(), timeout)
  try {
    const response = await fetch(`${BASE_URL}/api/v1${path}`, { ...options, signal: controller.signal })
    const data = await response.json()
    if (!response.ok) {
      throw new Error(typeof data.detail === 'string' ? data.detail : 'Permintaan tidak valid. Periksa gambar dan pilihan model.')
    }
    return data as T
  } catch (error) {
    if (error instanceof DOMException && error.name === 'AbortError') {
      throw new Error('Waktu tunggu habis. Backend mungkin masih memuat model; periksa terminal lalu coba lagi.')
    }
    if (error instanceof TypeError) throw new Error('Backend tidak terhubung. Jalankan backend lokal di port 8000.')
    throw error
  } finally {
    window.clearTimeout(timer)
  }
}

export function getHealth(): Promise<Health> {
  return request<Health>('/health', {}, 8_000)
}

export async function analyze(image: File, mode: Mode): Promise<Results> {
  const form = new FormData()
  form.append('image', image)
  if (mode === 'compare') return request<Results>('/compare', { method: 'POST', body: form })
  form.append('model', mode)
  const result = await request<Prediction>('/predict', { method: 'POST', body: form })
  return { [mode]: result }
}
