#!/bin/bash
# Quick Deploy Script for Sentinal AI MVP

echo "🛡️  Sentinal AI MVP - Deployment Checklist"
echo "=========================================="
echo ""

# Check Python version
echo "✓ Checking Python version..."
python --version

# Check if git is installed
echo "✓ Checking Git..."
git --version

# Create .streamlit config if needed
if [ ! -d ".streamlit" ]; then
  mkdir .streamlit
  cat > .streamlit/config.toml <<EOF
[theme]
primaryColor = "#667eea"
backgroundColor = "#f0f2f6"
secondaryBackgroundColor = "#e1e4e8"
textColor = "#262730"

[client]
showErrorDetails = true

[logger]
level = "info"
EOF
  echo "✓ Created .streamlit/config.toml"
fi

echo ""
echo "📋 Deployment Steps:"
echo "==================="
echo ""
echo "1. Initialize Git Repository:"
echo "   git init"
echo "   git add ."
echo "   git commit -m 'Initial commit: Sentinal AI MVP'"
echo "   git branch -M main"
echo ""
echo "2. Create GitHub Repository:"
echo "   - Go to https://github.com/new"
echo "   - Create repo: 'sentinal-ai-mvp'"
echo "   - Do NOT initialize with README/license"
echo ""
echo "3. Push to GitHub:"
echo "   git remote add origin https://github.com/YOUR_USERNAME/sentinal-ai-mvp.git"
echo "   git push -u origin main"
echo ""
echo "4. Deploy to Streamlit Cloud:"
echo "   - Go to https://streamlit.io/cloud"
echo "   - Click 'New app'"
echo "   - Select: sentinal-ai-mvp repo, main branch, app.py"
echo "   - Click 'Deploy'"
echo ""
echo "5. Wait 2-3 minutes for deployment"
echo "   - Your app URL will be: https://sentinal-ai-mvp.streamlit.app"
echo ""
echo "✨ All done! Your app is live!"
