#!/bin/bash

echo "🚀 Sentinal AI Full Stack - Quick Setup"
echo "========================================"
echo ""

# Check if Node is installed
if ! command -v node &> /dev/null; then
    echo "❌ Node.js is not installed. Please install from https://nodejs.org"
    exit 1
fi

echo "✅ Node.js found: $(node --version)"
echo ""

# Install dependencies
echo "📦 Installing dependencies..."
npm install

echo ""
echo "✅ Setup complete!"
echo ""
echo "📝 Next steps:"
echo "1. Create Supabase project at https://supabase.com"
echo "2. Copy your URL and anon key"
echo "3. Update .env.local with your credentials"
echo "4. Run: npm run dev"
echo "5. Open http://localhost:3000"
echo ""
echo "For production deployment:"
echo "  npm install -g vercel"
echo "  vercel"
echo ""
