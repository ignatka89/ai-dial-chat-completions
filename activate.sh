#!/bin/bash
# Quick activation script for the virtual environment

SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
VENV_PATH="$SCRIPT_DIR/.venv"

if [ ! -d "$VENV_PATH" ]; then
    echo "❌ Virtual environment not found at $VENV_PATH"
    echo "Creating virtual environment..."
    python3 -m venv "$VENV_PATH"
    
    # Install pip if needed
    if [ ! -f "$VENV_PATH/bin/pip" ]; then
        echo "Installing pip..."
        curl -sS https://bootstrap.pypa.io/get-pip.py | "$VENV_PATH/bin/python"
    fi
    
    echo "Installing dependencies..."
    "$VENV_PATH/bin/pip" install -r "$SCRIPT_DIR/requirements.txt"
fi

echo "✅ Activating virtual environment..."
source "$VENV_PATH/bin/activate"

echo ""
echo "🎉 Environment activated!"
echo ""
echo "Quick commands:"
echo "  - Check environment: python check_environment.py"
echo "  - Run app: python -m task.app"
echo "  - Deactivate: deactivate"
echo ""

# Check if API key is set
if [ -z "$DIAL_API_KEY" ]; then
    echo "⚠️  DIAL_API_KEY is not set"
    echo "   Set it with: export DIAL_API_KEY='your-api-key'"
    echo ""
fi

