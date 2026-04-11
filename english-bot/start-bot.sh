#!/bin/bash

set -e

echo "====================================="
echo " English Tutor Bot Setup + Start"
echo "====================================="

# Check Python
if ! command -v python3 &> /dev/null
then
    echo "❌ Python3 is not installed."
    exit 1
fi

cd "$(dirname "$0")"

# Create venv
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
fi

# Activate
source venv/bin/activate

# Ensure pip exists
python3 -m ensurepip --upgrade

# Upgrade pip
echo "⬆️ Upgrading pip..."
python3 -m pip install --upgrade pip

# Install deps
echo "📥 Installing dependencies..."
python3 -m pip install -r requirements.txt

# Check env
if [ ! -f ".env" ]; then
    echo "⚠️ Missing .env file"
    echo "Run: cp .env.example .env"
    exit 1
fi

# Run app
echo "🚀 Starting English Tutor Bot..."
streamlit run app.py