export const fruitLabels: Record<string, string> = {
  banana: 'Banana',
  apple: 'Maçã',
  mango: 'Manga',
  tomato: 'Tomate',
  strawberry: 'Morango',
  orange: 'Laranja',
  unknown: 'Desconhecida',
}

export const ripenessLabels: Record<string, string> = {
  unripe: 'Verde',
  ripe: 'Madura',
  rotten: 'Podre',
  unknown: 'Desconhecido',
}

export const modelModeLabels: Record<string, string> = {
  trained_model: 'Modelo treinado',
  heuristic_fallback: 'Análise por heurística',
}

export const statusLabels: Record<string, string> = {
  pending: 'Pendente',
  processing: 'Processando',
  completed: 'Concluída',
  failed: 'Falhou',
}

export function getModelModeLabel(modelMode: string | null | undefined): string {
  if (!modelMode) {
    return '—'
  }

  return modelModeLabels[modelMode] ?? modelMode
}

export function getStatusLabel(status: string | null | undefined): string {
  if (!status) {
    return '—'
  }

  return statusLabels[status] ?? status
}
