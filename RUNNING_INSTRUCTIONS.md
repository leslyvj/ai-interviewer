# Quick Start Guide

## Step 1: Start the Frontend

Open a terminal and run:
```bash
cd C:\Users\ragna\OneDrive\Desktop\ai-interviewer
npm run dev
```

This will start the Next.js frontend on `http://localhost:3000`

## Step 2: Start the Backend

Open a **second terminal** and run:
```bash
cd C:\Users\ragna\OneDrive\Desktop\ai-interviewer
python bot.py dev
```

This will:
- Start the token server (usually on port 8000)
- Launch the AI interviewer agent
- Connect to the LiveKit room

## Step 3: Access the Application

Open your browser and go to: `http://localhost:3000`

Click the "Start Interview" button to begin your AI-powered interview!

## Notes

- Make sure all API keys are properly configured in the `.env` file
- The backend may take a moment to initialize and connect to the LiveKit room
- If you encounter any issues, check the terminal outputs for error messages
