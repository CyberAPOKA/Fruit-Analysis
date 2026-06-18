import type { FruitAnalysisRecord } from '../types/fruitAnalysis'
import {
  getModelModeLabel,
  getStatusLabel,
  ripenessLabels,
} from '../constants/displayLabels'

interface AnalysisResultCardProps {
  result: FruitAnalysisRecord
  onClear: () => void
}

const ripenessColors: Record<string, string> = {
  unripe: '#22c55e',
  ripe: '#eab308',
  rotten: '#ef4444',
  unknown: '#6b7280',
}

export default function AnalysisResultCard({
  result,
  onClear,
}: AnalysisResultCardProps) {
  const ripenessKey = result.ripeness_status ?? 'unknown'
  const ripenessColor = ripenessColors[ripenessKey] ?? 'var(--accent)'

  return (
    <section className="result-card">
      <div className="result-card__header">
        <h2>Resultado da análise</h2>
        <button type="button" className="btn btn--ghost" onClick={onClear}>
          Nova análise
        </button>
      </div>

      <div className="result-card__body">
        <img
          src={result.image_url}
          alt={`Fruta analisada: ${result.fruit_display ?? 'Desconhecida'}`}
          className="result-card__image"
        />

        <dl className="result-grid">
          <div className="result-item">
            <dt>Fruta</dt>
            <dd>{result.fruit_display ?? '—'}</dd>
          </div>

          <div className="result-item">
            <dt>Estado</dt>
            <dd>
              <span
                className="ripeness-badge"
                style={{
                  backgroundColor: `${ripenessColor}22`,
                  color: ripenessColor,
                }}
              >
                {result.ripeness_display ??
                  ripenessLabels[ripenessKey] ??
                  '—'}
              </span>
            </dd>
          </div>

          <div className="result-item">
            <dt>Confiança</dt>
            <dd>
              {result.confidence !== null
                ? `${result.confidence.toFixed(2)}%`
                : '—'}
            </dd>
          </div>

          <div className="result-item">
            <dt>Modo do modelo</dt>
            <dd>{getModelModeLabel(result.model_mode)}</dd>
          </div>

          <div className="result-item">
            <dt>Versão do modelo</dt>
            <dd>{result.model_version ?? '—'}</dd>
          </div>

          <div className="result-item">
            <dt>Status</dt>
            <dd>{getStatusLabel(result.status)}</dd>
          </div>
        </dl>

        {result.predicted_label && (
          <p className="result-label">
            Label técnica: <code>{result.predicted_label}</code>
          </p>
        )}
      </div>
    </section>
  )
}
