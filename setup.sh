#!/bin/bash
# Quick setup script for AI Operations Assistant

echo "🚀 AI Operations Assistant - Setup Script"
echo "=========================================="
echo ""

# Check if .env exists
if [ -f .env ]; then
    echo "✅ .env file already exists"
else
    echo "📝 Creating .env file from template..."
    cp .env.example .env
    echo "⚠️  Please edit .env and add your API keys:"
    echo "   - OPENAI_API_KEY (get from: https://platform.openai.com/api-keys)"
    echo "   - OPENWEATHER_API_KEY (get from: https://openweathermap.org/api)"
    echo "   - GITHUB_TOKEN (optional, get from: https://github.com/settings/tokens)"
    echo ""
fi

# Check if virtual environment is activated
if [ -z "$VIRTUAL_ENV" ]; then
    echo "⚠️  Virtual environment not activated"
    echo "   Run: source env/bin/activate"
    echo ""
else
    echo "✅ Virtual environment is active"
fi

# Check if dependencies are installed
if python3 -c "import openai" 2>/dev/null; then
    echo "✅ Dependencies are installed"
else
    echo "📦 Installing dependencies..."
    pip3 install -r requirements.txt
fi

echo ""
echo "=========================================="
echo "✅ Setup complete!"
echo ""
echo "Next steps:"
echo "1. Edit .env file with your API keys"
echo "2. Run: python main.py"
echo ""
echo "Example usage:"
echo "  python main.py \"Find popular Python repos and weather in Bangalore\""
echo ""
