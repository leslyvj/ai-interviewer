# AI Interviewer Application

A full-stack AI-powered interview simulation using LiveKit for real-time audio communication.

## Architecture

The application consists of two main components:

1. **Frontend**: Next.js application (port 3000)
2. **Backend**: Python AI interviewer agent with token server (port 8000+)

## Prerequisites

- Node.js 18+ (for frontend)
- Python 3.12+ (for backend)
- LiveKit account credentials
- API keys for GROQ, Deepgram, and Cartesia services

## Setup

### 1. Install Dependencies

#### Frontend
```bash
cd C:\Users\ragna\OneDrive\Desktop\ai-interviewer
npm install
```

#### Backend
The Python dependencies are already installed in the `interview` virtual environment.

### 2. Configure Environment Variables

Create or update the `.env` file with your API keys:

```env
# LiveKit Server Credentials
LIVEKIT_URL=wss://your-livekit-url.livekit.cloud
LIVEKIT_API_KEY=your-api-key
LIVEKIT_API_SECRET=your-api-secret

# The Brain
GROQ_API_KEY=your-groq-api-key

# The Ears
DEEPGRAM_API_KEY=your-deepgram-api-key

# The Voice
CARTESIA_API_KEY=your-cartesia-api-key
```

## Running the Application

### Method 1: Run Frontend and Backend Separately

#### Start the Frontend
```bash
cd C:\Users\ragna\OneDrive\Desktop\ai-interviewer
npm run dev
```

The frontend will be available at `http://localhost:3000`

#### Start the Backend (in a separate terminal)
```bash
cd C:\Users\ragna\OneDrive\Desktop\ai-interviewer
python bot.py dev
```

The backend will:
- Start a token server on a free port (usually 8000)
- Launch the AI interviewer agent
- Connect to the LiveKit room

### Method 2: Run Everything with One Command (Windows)

Create a `start.bat` file:

```bat
@echo off
start "Frontend" cmd /k "cd /d C:\Users\ragna\OneDrive\Desktop\ai-interviewer && npm run dev"
timeout /t 5 /nobreak >nul
start "Backend" cmd /k "cd /d C:\Users\ragna\OneDrive\Desktop\ai-interviewer && python bot.py dev"
```

## How It Works

1. **Frontend**: The Next.js app connects to the LiveKit room using tokens from the backend
2. **Token Server**: The Python backend provides JWT tokens for authentication
3. **AI Agent**: The interviewer agent joins the same room and interacts with participants
4. **Real-time Audio**: Users can have a voice conversation with the AI interviewer

## Troubleshooting

### Unicode Encoding Errors
If you see Unicode encoding errors, ensure your terminal supports UTF-8 encoding or use the ASCII version of the code.

### Port Conflicts
The token server automatically finds a free port starting from 8000. If you need a specific port, modify the `find_free_port()` function.

### API Key Issues
Ensure all API keys in `.env` are valid and have sufficient credits.

## Development Notes

- The avatar functionality is commented out in the frontend but can be enabled with proper setup
- The AI uses Groq's Llama 3.3 70B model for intelligent conversation
- Deepgram provides speech-to-text transcription
- Cartesia provides text-to-speech with viseme support for avatar lip-sync
