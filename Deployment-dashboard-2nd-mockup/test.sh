#!/bin/bash

echo "==============================================="
echo "🧪 Testing Deployment Dashboard"
echo "==============================================="
echo ""

# Test 1: Check if files exist
echo "✓ Checking files..."
if [ -f "dashboard-DEMO.html" ]; then
    echo "  ✅ dashboard-DEMO.html found"
else
    echo "  ❌ dashboard-DEMO.html missing"
fi

if [ -f "dashboard-PRODUCTION.html" ]; then
    echo "  ✅ dashboard-PRODUCTION.html found"
else
    echo "  ❌ dashboard-PRODUCTION.html missing"
fi

if [ -f "backend_api.py" ]; then
    echo "  ✅ backend_api.py found"
else
    echo "  ❌ backend_api.py missing"
fi

echo ""

# Test 2: Check Python version
echo "✓ Checking Python..."
PYTHON_VERSION=$(python --version 2>&1 | cut -d' ' -f2)
echo "  Python version: $PYTHON_VERSION"

echo ""

# Test 3: Check dependencies
echo "✓ Checking dependencies..."
python -c "import fastapi" 2>/dev/null && echo "  ✅ fastapi installed" || echo "  ❌ fastapi missing"
python -c "import uvicorn" 2>/dev/null && echo "  ✅ uvicorn installed" || echo "  ❌ uvicorn missing"
python -c "import requests" 2>/dev/null && echo "  ✅ requests installed" || echo "  ❌ requests missing"

echo ""

# Test 4: Start backend and test API
echo "✓ Testing backend API..."
echo "  Starting backend server..."

# Start backend in background
python backend_api.py > /tmp/backend.log 2>&1 &
BACKEND_PID=$!

# Wait for server to start
sleep 3

# Test health endpoint
HEALTH_CHECK=$(curl -s http://localhost:8000/ 2>/dev/null | grep -o "online" || echo "failed")

if [ "$HEALTH_CHECK" = "online" ]; then
    echo "  ✅ Backend API is running"
    
    # Test deployments endpoint
    DEPLOYMENTS=$(curl -s http://localhost:8000/api/deployments 2>/dev/null)
    if [ ! -z "$DEPLOYMENTS" ]; then
        echo "  ✅ Deployments API working"
    else
        echo "  ⚠️  Deployments API returned empty response"
    fi
    
    # Test stats endpoint
    STATS=$(curl -s http://localhost:8000/api/stats 2>/dev/null)
    if [ ! -z "$STATS" ]; then
        echo "  ✅ Stats API working"
    else
        echo "  ⚠️  Stats API returned empty response"
    fi
else
    echo "  ❌ Backend API failed to start"
fi

# Stop backend
kill $BACKEND_PID 2>/dev/null
sleep 1

echo ""
echo "==============================================="
echo "📊 Summary"
echo "==============================================="
echo ""
echo "For DEMO (Manager Presentation):"
echo "  👉 Open dashboard-DEMO.html in your browser"
echo "     (Just double-click or drag to browser)"
echo ""
echo "For PRODUCTION (Real Data):"
echo "  1. python backend_api.py"
echo "  2. Open dashboard-PRODUCTION.html"
echo ""
echo "==============================================="
