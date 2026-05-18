#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"

PYTHON=""
for cmd in python3 python; do
  if command -v "$cmd" >/dev/null 2>&1; then
    PYTHON="$cmd"
    break
  fi
done

if [ -z "$PYTHON" ]; then
  echo "Python bulunamadı. Python 3.10 veya üzeri kurun."
  exit 1
fi

if [ ! -d .venv ]; then
  echo "Sanal ortam oluşturuluyor..."
  "$PYTHON" -m venv .venv
fi

# shellcheck source=/dev/null
source .venv/bin/activate
python -m pip install --upgrade pip -q
pip install -r requirements.txt

echo ""
echo "Uygulama başlatılıyor: http://localhost:8501"
echo "Kapatmak için Ctrl+C kullanın."
echo ""
streamlit run app.py
