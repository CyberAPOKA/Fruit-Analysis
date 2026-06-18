<?php

namespace App\Http\Controllers\Api;

use App\Http\Controllers\Controller;
use App\Models\FruitAnalysis;
use Illuminate\Http\JsonResponse;
use Illuminate\Http\Request;
use Illuminate\Support\Facades\Http;
use Illuminate\Support\Facades\Log;
use Illuminate\Support\Facades\Storage;
use Throwable;

class FruitAnalysisController extends Controller
{
    public function index(): JsonResponse
    {
        $analyses = FruitAnalysis::query()
            ->latest()
            ->limit(10)
            ->get()
            ->map(fn (FruitAnalysis $analysis) => $this->formatAnalysis($analysis));

        return response()->json([
            'success' => true,
            'data' => $analyses,
        ]);
    }

    public function show(FruitAnalysis $fruitAnalysis): JsonResponse
    {
        return response()->json([
            'success' => true,
            'data' => $this->formatAnalysis($fruitAnalysis),
        ]);
    }

    public function store(Request $request): JsonResponse
    {
        $request->validate([
            'image' => ['required', 'image', 'mimes:jpg,jpeg,png,webp', 'max:5120'],
        ]);

        $analysis = null;

        try {
            $path = $request->file('image')->store('fruit-analyses', 'public');

            $analysis = FruitAnalysis::create([
                'image_path' => $path,
                'status' => FruitAnalysis::STATUS_PENDING,
            ]);

            $analysis->update(['status' => FruitAnalysis::STATUS_PROCESSING]);

            $fullPath = Storage::disk('public')->path($path);
            $filename = basename($path);

            $response = Http::timeout(120)
                ->attach('image', file_get_contents($fullPath), $filename)
                ->post(rtrim(config('services.ai.url'), '/').'/predict');

            if ($response->failed()) {
                $detail = $response->json('detail');

                throw new \RuntimeException(
                    is_string($detail) ? $detail : ($response->body() ?: 'AI service error.')
                );
            }

            $data = $response->json();

            $analysis->update([
                'fruit_name' => $data['fruit'] ?? null,
                'ripeness_status' => $data['ripeness'] ?? null,
                'predicted_label' => $data['label'] ?? null,
                'fruit_display' => $data['fruit_display'] ?? null,
                'ripeness_display' => $data['ripeness_display'] ?? null,
                'confidence' => $data['confidence'] ?? null,
                'model_mode' => $data['model_mode'] ?? null,
                'model_version' => $data['model_version'] ?? null,
                'raw_response' => $data,
                'status' => FruitAnalysis::STATUS_COMPLETED,
                'processed_at' => now(),
            ]);

            return response()->json([
                'success' => true,
                'data' => $this->formatAnalysis($analysis->fresh()),
            ]);
        } catch (Throwable $exception) {
            Log::error('Fruit analysis failed', [
                'message' => $exception->getMessage(),
                'analysis_id' => $analysis?->id,
            ]);

            if ($analysis) {
                $analysis->update([
                    'status' => FruitAnalysis::STATUS_FAILED,
                    'error_message' => $exception->getMessage(),
                ]);
            }

            return response()->json([
                'success' => false,
                'message' => 'Não foi possível analisar a imagem.',
                'data' => [
                    'id' => $analysis?->id,
                    'status' => FruitAnalysis::STATUS_FAILED,
                    'error_message' => $exception->getMessage(),
                ],
            ], 422);
        }
    }

    private function formatAnalysis(FruitAnalysis $analysis): array
    {
        return [
            'id' => $analysis->id,
            'image_url' => Storage::disk('public')->url($analysis->image_path),
            'fruit_name' => $analysis->fruit_name,
            'ripeness_status' => $analysis->ripeness_status,
            'predicted_label' => $analysis->predicted_label,
            'fruit_display' => $analysis->fruit_display,
            'ripeness_display' => $analysis->ripeness_display,
            'confidence' => $analysis->confidence !== null ? (float) $analysis->confidence : null,
            'model_mode' => $analysis->model_mode,
            'model_version' => $analysis->model_version,
            'status' => $analysis->status,
            'processed_at' => $analysis->processed_at?->toIso8601String(),
        ];
    }
}
