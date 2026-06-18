<?php

use Illuminate\Database\Migrations\Migration;
use Illuminate\Database\Schema\Blueprint;
use Illuminate\Support\Facades\Schema;

return new class extends Migration
{
    public function up(): void
    {
        Schema::create('fruit_analyses', function (Blueprint $table) {
            $table->id();
            $table->string('image_path');
            $table->string('fruit_name')->nullable();
            $table->string('ripeness_status')->nullable();
            $table->decimal('confidence', 5, 2)->nullable();
            $table->string('status')->default('pending');
            $table->json('raw_response')->nullable();
            $table->text('error_message')->nullable();
            $table->timestamp('processed_at')->nullable();
            $table->timestamps();
        });
    }

    public function down(): void
    {
        Schema::dropIfExists('fruit_analyses');
    }
};
