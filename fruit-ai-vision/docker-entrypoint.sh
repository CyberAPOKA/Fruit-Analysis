#!/bin/bash
set -e

if [ ! -f requirements.txt ]; then
  echo "Creating default requirements.txt..."
  cat > requirements.txt <<'EOF'
fastapi
uvicorn
ultralytics
pillow
opencv-python
numpy
python-multipart
EOF
fi

pip install -q -r requirements.txt

exec "$@"
