import apiClient from './apiClient'
import type {
  FruitAnalysisListResponse,
  FruitAnalysisResponse,
  FruitAnalysisSuccessResponse,
} from '../types/fruitAnalysis'

export async function analyzeFruit(image: File): Promise<FruitAnalysisResponse> {
  const formData = new FormData()
  formData.append('image', image)

  const { data } = await apiClient.post<FruitAnalysisResponse>(
    '/fruit-analyses',
    formData,
    {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
    },
  )

  return data
}

export async function fetchRecentAnalyses(): Promise<FruitAnalysisSuccessResponse['data'][]> {
  const { data } = await apiClient.get<FruitAnalysisListResponse>('/fruit-analyses')
  return data.data
}

export async function fetchAnalysisById(
  analysisId: number,
): Promise<FruitAnalysisSuccessResponse['data']> {
  const { data } = await apiClient.get<FruitAnalysisSuccessResponse>(
    `/fruit-analyses/${analysisId}`,
  )

  return data.data
}
