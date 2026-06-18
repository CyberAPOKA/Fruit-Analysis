export interface FruitAnalysisRecord {
  id: number
  image_url: string
  fruit_name: string | null
  ripeness_status: string | null
  predicted_label: string | null
  fruit_display: string | null
  ripeness_display: string | null
  confidence: number | null
  model_mode: string | null
  model_version: string | null
  status: string
  processed_at?: string | null
  error_message?: string | null
}

export interface FruitAnalysisSuccessResponse {
  success: true
  data: FruitAnalysisRecord
}

export interface FruitAnalysisListResponse {
  success: true
  data: FruitAnalysisRecord[]
}

export interface FruitAnalysisErrorResponse {
  success: false
  message: string
  data: {
    id?: number
    status: string
    error_message?: string
  }
}

export type FruitAnalysisResponse =
  | FruitAnalysisSuccessResponse
  | FruitAnalysisErrorResponse

export type ModelMode = 'trained_model' | 'heuristic_fallback'
