#!/bin/bash

# Car Plate & Color Recognition System Launcher
# This script activates the virtual environment and runs the Streamlit application

echo "🚀 Starting Car Plate & Color Recognition System..."
echo "📍 Activating virtual environment..."

# Activate the virtual environment
source venv/bin/activate

echo "✅ Virtual environment activated"
echo "📦 Checking dependencies..."

# Check if required packages are installed
python -c "import streamlit, torch, cv2, easyocr" 2>/dev/null
if [ $? -eq 0 ]; then
    echo "✅ All dependencies are available"
else
    echo "❌ Some dependencies are missing. Please run: pip install -r requirements.txt"
    exit 1
fi

echo "🌐 Starting Streamlit application..."
echo "🔗 Local URL: http://localhost:8501"
echo "🔗 Network URL: http://$(hostname -I | awk '{print $1}'):8501"
echo ""
echo "Press Ctrl+C to stop the application"
echo ""

# Run the Streamlit app
streamlit run app.py --server.port 8501