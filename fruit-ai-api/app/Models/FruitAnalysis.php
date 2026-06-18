<?php

namespace App\Models;

use Illuminate\Database\Eloquent\Model;

class FruitAnalysis extends Model
{
    public const STATUS_PENDING = 'pending';

    public const STATUS_PROCESSING = 'processing';

    public const STATUS_COMPLETED = 'completed';

    public const STATUS_FAILED = 'failed';

    protected $fillable = [
        'image_path',
        'fruit_name',
        'ripeness_status',
        'predicted_label',
        'fruit_display',
        'ripeness_display',
        'confidence',
        'model_mode',
        'model_version',
        'status',
        'raw_response',
        'error_message',
        'processed_at',
    ];

    protected function casts(): array
    {
        return [
            'confidence' => 'decimal:2',
            'raw_response' => 'array',
            'processed_at' => 'datetime',
        ];
    }
}
