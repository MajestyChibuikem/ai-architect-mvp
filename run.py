#!/usr/bin/env python3
"""
AI Architect MVP - Startup Script
Run this file to start the application
"""

import subprocess
import sys
import os
from pathlib import Path

def check_dependencies():
    """Check if required packages are installed"""
    try:
        import fastapi
        import uvicorn
        import svgwrite
        print("✅ All dependencies are installed")
        return True
    except ImportError as e:
        print(f"❌ Missing dependency: {e}")
        print("Please run: pip install -r requirements.txt")
        return False

def start_server():
    """Start the FastAPI server"""
    backend_path = Path(__file__).parent / "backend"
    os.chdir(backend_path)
    
    print("🚀 Starting AI Architect MVP...")
    print("📍 Server will be available at: http://localhost:8000")
    print("🔄 Press Ctrl+C to stop the server")
    print("-" * 50)
    
    try:
        subprocess.run([sys.executable, "main.py"])
    except KeyboardInterrupt:
        print("\n👋 Server stopped. Thanks for using AI Architect MVP!")

if __name__ == "__main__":
    print("🏠 AI Architect MVP - Student Project")
    print("=" * 50)
    
    if check_dependencies():
        start_server()
    else:
        sys.exit(1)

