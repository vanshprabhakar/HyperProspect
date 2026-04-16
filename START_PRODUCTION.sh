#!/bin/bash

echo "=========================================="
echo "🚀 Starting Production System"
echo "=========================================="
echo

# Check if backend/.env exists
if [ ! -f "backend/.env" ]; then
    echo "⚠️  No backend/.env file found!"
    echo "Creating from template..."
    cp backend/.env.example backend/.env
    echo
    echo "⚠️  IMPORTANT: Edit backend/.env with your AWS credentials:"
    echo "   AWS_REGION=us-east-1"
    echo "   AWS_ACCESS_KEY_ID=your_key"
    echo "   AWS_SECRET_ACCESS_KEY=your_secret"
    echo
    read -p "Press Enter after configuring .env file..."
fi

# Check if frontend .env exists
if [ ! -f ".env" ]; then
    echo "Creating frontend .env..."
    echo "VITE_API_URL=http://localhost:5001" > .env
    echo "VITE_API_KEY=dev-key-123" >> .env
    echo "✅ Frontend .env created"
fi

echo
echo "📦 Checking dependencies..."
echo

# Check Python dependencies
if ! python3 -c "import flask" 2>/dev/null; then
    echo "Installing backend dependencies..."
    cd backend && pip3 install -r requirements.txt && cd ..
else
    echo "✅ Backend dependencies OK"
fi

# Check Node dependencies
if [ ! -d "node_modules" ]; then
    echo "Installing frontend dependencies..."
    npm install
else
    echo "✅ Frontend dependencies OK"
fi

echo
echo "=========================================="
echo "🎯 Starting Services"
echo "=========================================="
echo

# Start backend in background
echo "Starting backend on port 5001..."
cd backend
python3 api.py > ../backend.log 2>&1 &
BACKEND_PID=$!
cd ..

# Wait for backend to start
sleep 3

# Check if backend is running
if curl -s http://localhost:5001/api/health > /dev/null 2>&1; then
    echo "✅ Backend running (PID: $BACKEND_PID)"
else
    echo "❌ Backend failed to start - check backend.log"
    kill $BACKEND_PID 2>/dev/null
    exit 1
fi

# Start frontend
echo "Starting frontend on port 3000..."
npm run dev &
FRONTEND_PID=$!

echo
echo "=========================================="
echo "✅ System Started Successfully!"
echo "=========================================="
echo
echo "📍 Access Points:"
echo "   Frontend: http://localhost:3000"
echo "   Backend:  http://localhost:5001"
echo
echo "📊 Process IDs:"
echo "   Backend:  $BACKEND_PID"
echo "   Frontend: $FRONTEND_PID"
echo
echo "📝 Logs:"
echo "   Backend:  tail -f backend.log"
echo "   Frontend: (see terminal output)"
echo
echo "🛑 To stop:"
echo "   kill $BACKEND_PID $FRONTEND_PID"
echo
echo "🧪 Test API:"
echo '   curl -X POST http://localhost:5001/api/analyze \'
echo '     -H "Content-Type: application/json" \'
echo '     -d '"'"'{"company_name": "Razorpay", "website": "https://razorpay.com"}'"'"
echo
echo "=========================================="

# Wait for frontend to start
sleep 5

# Try to open browser
if command -v open &> /dev/null; then
    open http://localhost:3000
elif command -v xdg-open &> /dev/null; then
    xdg-open http://localhost:3000
fi

# Keep script running
echo
echo "Press Ctrl+C to stop all services..."
trap "kill $BACKEND_PID $FRONTEND_PID 2>/dev/null; exit" INT
wait
