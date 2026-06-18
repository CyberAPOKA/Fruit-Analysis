import { useEffect, useState } from 'react'
import { fetchRecentAnalyses } from '../services/fruitAnalysisService'
import type { FruitAnalysisRecord } from '../types/fruitAnalysis'
import { getStatusLabel } from '../constants/displayLabels'

interface RecentAnalysesProps {
  refreshKey: number
}

export default function RecentAnalyses({ refreshKey }: RecentAnalysesProps) {
  const [analyses, setAnalyses] = useState<FruitAnalysisRecord[]>([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    let isMounted = true

    async function loadAnalyses() {
      setLoading(true)

      try {
        const data = await fetchRecentAnalyses()
        if (isMounted) {
          setAnalyses(data)
        }
      } catch {
        if (isMounted) {
          setAnalyses([])
        }
      } finally {
        if (isMounted) {
          setLoading(false)
        }
      }
    }

    loadAnalyses()

    return () => {
      isMounted = false
    }
  }, [refreshKey])

  if (loading) {
    return (
      <section className="recent-analyses">
        <h2>Análises recentes</h2>
        <p className="recent-analyses__empty">Carregando...</p>
      </section>
    )
  }

  if (analyses.length === 0) {
    return (
      <section className="recent-analyses">
        <h2>Análises recentes</h2>
        <p className="recent-analyses__empty">Nenhuma análise registrada ainda.</p>
      </section>
    )
  }

  return (
    <section className="recent-analyses">
      <h2>Análises recentes</h2>
      <ul className="recent-analyses__list">
        {analyses.map((analysis) => (
          <li key={analysis.id} className="recent-analyses__item">
            <img
              src={analysis.image_url}
              alt={analysis.fruit_display ?? 'Fruta analisada'}
              className="recent-analyses__thumb"
            />
            <div>
              <strong>{analysis.fruit_display ?? 'Desconhecida'}</strong>
              <span>{analysis.ripeness_display ?? 'Desconhecido'}</span>
              <small>{getStatusLabel(analysis.status)}</small>
            </div>
          </li>
        ))}
      </ul>
    </section>
  )
}
