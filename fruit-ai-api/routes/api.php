<?php

use App\Http\Controllers\Api\FruitAnalysisController;
use Illuminate\Http\Request;
use Illuminate\Support\Facades\Route;

Route::get('/fruit-analyses', [FruitAnalysisController::class, 'index']);
Route::post('/fruit-analyses', [FruitAnalysisController::class, 'store']);
Route::get('/fruit-analyses/{fruitAnalysis}', [FruitAnalysisController::class, 'show']);

Route::get('/user', function (Request $request) {
    return $request->user();
})->middleware('auth:sanctum');
