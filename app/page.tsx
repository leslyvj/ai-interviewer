"use client";

import {
  LiveKitRoom,
  RoomAudioRenderer,
  useRoomContext,
} from "@livekit/components-react";
import { useEffect, useState, useRef } from "react";
// import { Avatar } from "@livekit/avatar";   // ✅ LOCAL NPM IMPORT — NOT CDN

export default function Home() {
  const [token, setToken] = useState("");
  const [url, setUrl] = useState("");
  const [roomName] = useState("interview-room");
  const [isStarted, setIsStarted] = useState(false);

  useEffect(() => {
    (async () => {
      try {
        const resp = await fetch(`/api/token?room=${roomName}&username=candidate`);
        const data = await resp.json();
        setToken(data.token);
        setUrl(data.url);
      } catch (e) {
        console.error("Token fetch failed:", e);
      }
    })();
  }, [roomName]);

  if (!token || !url) {
    return <div className="flex items-center justify-center h-screen w-full bg-black text-white">Loading…</div>;
  }

  if (!isStarted) {
    return (
      <div className="flex items-center justify-center h-screen w-full bg-black text-white">
        <button 
          onClick={() => setIsStarted(true)}
          className="px-8 py-4 bg-blue-600 hover:bg-blue-700 rounded-lg text-xl font-bold transition-colors cursor-pointer"
        >
          Start Interview
        </button>
      </div>
    );
  }

  return (
    <LiveKitRoom
      token={token}
      serverUrl={url}
      connect={true}
      audio={true}
      video={false}
      className="flex flex-col items-center justify-center h-screen w-full bg-black"
    >
      <div className="relative w-[600px] h-[600px]">
        <AvatarComponent />
      </div>
      <RoomAudioRenderer />
    </LiveKitRoom>
  );
}

function AvatarComponent() {
  const room = useRoomContext();
  const containerRef = useRef(null);
  const avatarRef = useRef(null);

  useEffect(() => {
    if (!room || !containerRef.current) return;

    let avatarInstance: any = null;

    const loadAvatar = async () => {
      try {
        console.log("Avatar package not found. Using placeholder.");
        // Placeholder for avatar loading logic
        if (containerRef.current) {
            (containerRef.current as HTMLDivElement).innerHTML = "<div style='color:white; text-align:center; padding-top: 200px;'>Avatar Library Unavailable<br/>(Using Audio Only)</div>";
        }
      } catch (err) {
        console.error("Failed to load avatar:", err);
      }
    };

    loadAvatar();

    return () => {
      try {
        avatarInstance?.destroy?.();
        avatarInstance?.element?.remove();
      } catch {}
    };
  }, [room]);

  return <div ref={containerRef} className="w-full h-full" />;
}
