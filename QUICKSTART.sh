#!/bin/bash

# Sales Intelligence Platform - Quick Start Script
# This script will set up and launch your application

echo "🚀 Sales Intelligence Platform - Quick Start"
echo "============================================"
echo ""

# Check if Node.js is installed
if ! command -v node &> /dev/null; then
    echo "❌ Node.js is not installed"
    echo "Please install Node.js from: https://nodejs.org/"
    exit 1
fi

echo "✅ Node.js version: $(node --version)"
echo "✅ npm version: $(npm --version)"
echo ""

# Check if we're in the right directory
if [ ! -f "package.json" ]; then
    echo "❌ Error: package.json not found"
    echo "Please run this script from the project root directory"
    exit 1
fi

# Create .env file if it doesn't exist
if [ ! -f ".env" ]; then
    echo "📝 Creating .env file..."
    cp .env.example .env
    echo "✅ .env file created"
else
    echo "✅ .env file already exists"
fi
echo ""

# Install dependencies
echo "📦 Installing dependencies..."
echo "This may take a few minutes..."
echo ""
npm install

if [ $? -eq 0 ]; then
    echo ""
    echo "✅ Dependencies installed successfully!"
else
    echo ""
    echo "❌ Error installing dependencies"
    exit 1
fi

echo ""
echo "============================================"
echo "✨ Setup Complete!"
echo "============================================"
echo ""
echo "📊 Project Summary:"
echo "  • 5 Pages: Dashboard, Search, Profile, Alerts, Client Intelligence"
echo "  • 11 Components: Cards, Forms, Modals, etc."
echo "  • React 18 + Vite + Tailwind CSS"
echo "  • Production-ready with API integration"
echo ""
echo "🎯 Next Steps:"
echo "  1. Start dev server:  npm run dev"
echo "  2. Open browser:      http://localhost:3000"
echo "  3. Build for prod:    npm run build"
echo ""
echo "📚 Documentation:"
echo "  • README.md          - Full documentation"
echo "  • PROJECT_SUMMARY.md - Feature overview"
echo "  • SETUP_GUIDE.md     - Detailed setup guide"
echo ""
echo "Starting development server in 3 seconds..."
sleep 3

# Start the development server
npm run dev
