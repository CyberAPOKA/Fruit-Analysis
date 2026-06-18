<?php

use Illuminate\Database\Migrations\Migration;
use Illuminate\Database\Schema\Blueprint;
use Illuminate\Support\Facades\Schema;

return new class extends Migration
{
    public function up(): void
    {
        Schema::table('fruit_analyses', function (Blueprint $table) {
            $table->string('predicted_label')->nullable()->after('ripeness_status');
            $table->string('fruit_display')->nullable()->after('predicted_label');
            $table->string('ripeness_display')->nullable()->after('fruit_display');
            $table->string('model_mode')->nullable()->after('confidence');
            $table->string('model_version')->nullable()->after('model_mode');
        });
    }

    public function down(): void
    {
        Schema::table('fruit_analyses', function (Blueprint $table) {
            $table->dropColumn([
                'predicted_label',
                'fruit_display',
                'ripeness_display',
                'model_mode',
                'model_version',
            ]);
        });
    }
};
