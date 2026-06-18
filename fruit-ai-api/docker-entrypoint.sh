#!/bin/bash
set -e

cd /var/www/html

if [ ! -f .env ]; then
  cp .env.example .env
fi

set_env() {
  key="$1"
  value="$2"
  if grep -q "^${key}=" .env; then
    sed -i "s|^${key}=.*|${key}=${value}|" .env
  else
    echo "${key}=${value}" >> .env
  fi
}

set_env APP_URL "${APP_URL:-http://127.0.0.1:9001}"
set_env FRONTEND_URL "${FRONTEND_URL:-http://127.0.0.1:9000}"
set_env AI_SERVICE_URL "${AI_SERVICE_URL:-http://fruit-ai-vision:9002}"
set_env DB_CONNECTION "${DB_CONNECTION:-mysql}"
set_env DB_HOST "${DB_HOST:-mysql}"
set_env DB_PORT "${DB_PORT:-3306}"
set_env DB_DATABASE "${DB_DATABASE:-fruit_ai}"
set_env DB_USERNAME "${DB_USERNAME:-fruit_ai}"
set_env DB_PASSWORD "${DB_PASSWORD:-secret}"

if [ ! -d vendor ] || [ ! -f vendor/autoload.php ]; then
  echo "Installing Composer dependencies..."
  composer install --no-interaction --prefer-dist
fi

if ! grep -qE '^APP_KEY=base64:' .env; then
  echo "Generating application key..."
  php artisan key:generate --force
fi

php artisan config:clear

php artisan storage:link --force 2>/dev/null || php artisan storage:link

echo "Running migrations..."
php artisan migrate --force

exec php artisan serve --host=0.0.0.0 --port=9001
