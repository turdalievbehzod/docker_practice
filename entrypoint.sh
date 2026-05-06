#!/bin/bash
set -e

echo "🚀 Starting application..."

# Only web runs migrations — celery just starts
if [ "$RUN_MIGRATIONS" = "true" ]; then
    echo "🗄️  Running migrations..."
    python manage.py migrate --no-input

    echo "📦 Collecting static files..."
#    python manage.py collectstatic --no-input

    echo "✅ Done!"
fi

echo "🌐 Starting server..."
exec "$@"