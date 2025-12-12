# bot.py
import asyncio
import os
import threading
from dotenv import load_dotenv

from livekit.agents import (
    AutoSubscribe,
    JobContext,
    WorkerOptions,
    cli,
)
from livekit.agents.voice import Agent as VoiceAgent, AgentSession

from livekit.plugins import deepgram, cartesia, silero, openai
from livekit import api as lk_api

# ---------------------------------
# Load environment variables
# ---------------------------------
load_dotenv(override=True)

LIVEKIT_URL = os.getenv("LIVEKIT_URL")
API_KEY = os.getenv("LIVEKIT_API_KEY")
API_SECRET = os.getenv("LIVEKIT_API_SECRET")

CURRENT_ROOM = None   # Will be updated when agent joins a room


# ================================================================
# TOKEN SERVER (Safe, Single-Start, Auto Port)
# ================================================================
from fastapi import FastAPI
from fastapi.responses import JSONResponse
import uvicorn
import socket


def find_free_port(start_port=8000, max_tries=50):
    """Finds an available port for the token server."""
    port = start_port
    for _ in range(max_tries):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            try:
                s.bind(("0.0.0.0", port))
                return port
            except OSError:
                port += 1
    raise RuntimeError("❌ No free port found for token server")


TOKEN_SERVER_PORT = find_free_port()

# FastAPI app
app = FastAPI()


@app.get("/")
def root():
    return {"message": "LiveKit Agent Backend Running. Please visit the frontend at http://localhost:3001"}


@app.get("/token")
def get_token():
    """Frontend calls this to retrieve LiveKit token & room."""
    room_name = "interview-room"
    participant_identity = f"candidate-{find_free_port(10000, 100)}" # unique identity

    token = (
        lk_api.AccessToken(API_KEY, API_SECRET)
        .with_identity(participant_identity)
        .with_grants(
            lk_api.VideoGrants(
                room_join=True,
                room=room_name,
            )
        )
    )

    return {
        "token": token.to_jwt(),
        "url": LIVEKIT_URL,
        "room": room_name,
        "port": TOKEN_SERVER_PORT
    }


def start_token_server():
    """Starts the FastAPI token server."""
    print(f"[TOKEN] Token server running on port {TOKEN_SERVER_PORT}")
    uvicorn.run(app, host="0.0.0.0", port=TOKEN_SERVER_PORT)


# ================================================================
# AI INTERVIEWER AGENT
# ================================================================
async def entrypoint(ctx: JobContext):
    global CURRENT_ROOM
    print("[LAUNCH] Starting AI Interviewer...")

    # Connect the agent to LiveKit room
    await ctx.connect(auto_subscribe=AutoSubscribe.AUDIO_ONLY)

    # Save room name (frontend needs this)
    CURRENT_ROOM = ctx.room.name
    print(f"[ROOM] Agent joined room: {CURRENT_ROOM}")

    # Wait for a participant to join
    participant = await ctx.wait_for_participant()
    print(f"[PARTICIPANT] Participant joined: {participant.identity}")

    # Define voice agent
    agent = VoiceAgent(
        instructions=(
            "You are a senior technical recruiter. "
            "Ask short questions (1–2 sentences). "
            "Be conversational but rigorous."
        ),
        stt=deepgram.STT(),
        llm=openai.LLM(
            base_url="http://localhost:11434/v1",
            model="qwen2.5:latest",
            api_key="ollama",
        ),
        tts=cartesia.TTS(
            voice="79a125e8-cd45-4c13-8a67-188112f4dd22",
            model="sonic",          # enables visemes for avatar lip sync
        ),
        vad=silero.VAD.load(),      # detects when user stops speaking
    )

    session = AgentSession()
    await session.start(agent, room=ctx.room)

    await session.say(
        "Hello! I'm your AI interviewer. Could you introduce yourself?",
        allow_interruptions=True,
    )

    print("[RUNNING] Interviewer is running...")


# ================================================================
# MAIN — Start token server, then start worker
# ================================================================
if __name__ == "__main__":
    # Start token server ONCE (main process only)
    threading.Thread(target=start_token_server, daemon=True).start()

    # Start LiveKit Agent worker
    # Use dev mode logic even for 'start' to ensure it connects to the room
    cli.run_app(
        WorkerOptions(entrypoint_fnc=entrypoint)
    )
