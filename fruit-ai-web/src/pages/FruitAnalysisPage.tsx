import { useEffect, useState } from 'react'
import axios from 'axios'
import AnalysisResultCard from '../components/AnalysisResultCard'
import ImageUploader from '../components/ImageUploader'
import RecentAnalyses from '../components/RecentAnalyses'
import { analyzeFruit } from '../services/fruitAnalysisService'
import type { FruitAnalysisRecord } from '../types/fruitAnalysis'
import './FruitAnalysisPage.css'

export default function FruitAnalysisPage() {
  const [file, setFile] = useState<File | null>(null)
  const [previewUrl, setPreviewUrl] = useState<string | null>(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)
  const [result, setResult] = useState<FruitAnalysisRecord | null>(null)
  const [refreshKey, setRefreshKey] = useState(0)

  useEffect(() => {
    if (!file) {
      setPreviewUrl(null)
      return
    }

    const objectUrl = URL.createObjectURL(file)
    setPreviewUrl(objectUrl)

    return () => URL.revokeObjectURL(objectUrl)
  }, [file])

  const handleFileSelect = (selectedFile: File) => {
    setError(null)
    setResult(null)
    setFile(selectedFile)
  }

  const handleClear = () => {
    setFile(null)
    setResult(null)
    setError(null)
  }

  const handleAnalyze = async () => {
    if (!file) {
      return
    }

    setLoading(true)
    setError(null)
    setResult(null)

    try {
      const response = await analyzeFruit(file)

      if (response.success) {
        setResult(response.data)
        setRefreshKey((current) => current + 1)
      } else {
        setError(response.message)
      }
    } catch (err) {
      if (axios.isAxiosError(err)) {
        const apiMessage = err.response?.data?.message
        setError(
          typeof apiMessage === 'string'
            ? apiMessage
            : 'Erro ao comunicar com a API.',
        )
      } else {
        setError('Erro inesperado. Tente novamente.')
      }
    } finally {
      setLoading(false)
    }
  }

  return (
    <main className="fruit-page">
      <header className="fruit-page__header">
        <p className="fruit-page__eyebrow">Fruit Analysis</p>
        <h1>Análise de Maturação de Frutas</h1>
        <p className="fruit-page__subtitle">
          Envie uma imagem de uma fruta e veja a identificação e o estado de
          maturação.
        </p>
      </header>

      <section className="info-banner">
        Este projeto utiliza um modelo de classificação por imagem. Quando o
        modelo treinado ainda não está disponível, o sistema usa uma análise
        inicial por cor e detecção de objetos.
      </section>

      <ImageUploader
        file={file}
        previewUrl={previewUrl}
        disabled={loading}
        onFileSelect={handleFileSelect}
        onClear={handleClear}
        onError={setError}
      />

      <div className="fruit-page__actions">
        <button
          type="button"
          className="btn btn--primary"
          onClick={handleAnalyze}
          disabled={!file || loading}
        >
          {loading ? 'Analisando imagem...' : 'Analisar fruta'}
        </button>
      </div>

      {loading && (
        <div className="loading-state" role="status">
          <span className="loading-spinner" />
          <p>Analisando imagem...</p>
        </div>
      )}

      {error && (
        <div className="alert alert--error" role="alert">
          {error}
        </div>
      )}

      {result && !loading && (
        <AnalysisResultCard result={result} onClear={handleClear} />
      )}

      <RecentAnalyses refreshKey={refreshKey} />
    </main>
  )
}
