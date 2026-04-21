# 🎙️ Voice AI Agent – Real-Time Clinical Appointment System

## Overview

This project is a **real-time voice AI agent** that handles clinical appointment booking, cancellation, and rescheduling using speech input.  
It is built as a modular backend system with FastAPI and a rule-based agent architecture.

The system converts speech → text → intent → tool execution → response → speech output.

---

## 🧠 System Architecture

Voice Input
↓
Whisper STT (Speech-to-Text)
↓
Agent (Intent Router)
↓
Tool Layer (Booking System)
↓
Memory Layer (Session Tracking)
↓
Response Generator
↓
TTS (Text-to-Speech)


---

## 🚀 Features

### 1. Voice Interaction
- Accepts audio input via API
- Converts speech to text using Whisper (offline model)

### 2. Appointment Management
- Book appointments
- Cancel appointments
- Reschedule appointments
- Prevents double booking conflicts

### 3. Agent System (Tool-based)
- Intent classification (book / cancel / reschedule)
- Routes request to correct tool automatically

### 4. Memory System
- Stores user session history in-memory
- Maintains context per user

### 5. Speech Output
- Converts system response to audio using pyttsx3

---

## ⚙️ Tech Stack

- Python
- FastAPI
- faster-whisper (STT)
- pyttsx3 (TTS)
- Regex-based NLP (lightweight intent extraction)

---

## 📁 Project Structure


voice-ai-agent/
│
├── backend/
│ ├── app.py
│ ├── routes/
│ │ └── voice_routes.py
│ │
│ ├── core/
│ │ ├── agent.py
│ │ ├── tools.py
│ │ └── memory.py
│ │
│ ├── services/
│ │ ├── stt_service.py
│ │ ├── tts_service.py
│ │ ├── booking_service.py
│ │ └── nlp_service.py
│
├── requirements.txt
└── README.md


---

## ⚙️ Installation & Setup

### 1. Clone Repository
```bash
git clone <repo-url>
cd voice-ai-agent
2. Install Dependencies
pip install -r requirements.txt
3. Run Server
python -m uvicorn backend.app:app --reload
4. Open API Docs
http://127.0.0.1:8000/docs
📡 API Endpoint
POST /voice

Description: Accepts audio file and returns AI response.

Request:
Form-data:
file: audio (.wav)
📤 Example Request
curl -X POST "http://127.0.0.1:8000/voice" \
-F "file=@Book.wav"
📥 Example Response
{
  "user_text": "Book appointment with Dr Rao at 5pm",
  "response": "Appointment booked with Dr Rao at 5pm",
  "latency_ms": 3200
}
🧩 Core Design Decisions
1. Rule-Based Agent (No LLM Dependency)
Ensures low latency
Fully deterministic behavior
Easy tool routing
2. Tool-Based Architecture
Separate booking logic from agent
Makes system scalable and modular
3. In-Memory Storage
Used for simplicity
Can be upgraded to Redis for production
⚡ Performance Considerations
Whisper "tiny" model used for low latency
Blocking TTS is optional and can be optimized
No external API dependency for inference layer
📊 Limitations
No persistent database (data resets on restart)
Basic NLP extraction (regex-based)
No multilingual support implemented yet
No Redis or distributed memory
🚀 Future Improvements
Add multilingual support (English, Hindi, Tamil)
Integrate Redis for persistent session memory
Replace rule-based agent with LLM tool-calling
Add background job system for outbound reminders
Optimize latency under 450ms target
🧠 Key Learning

This project demonstrates:

Real-time voice pipeline design
Tool-based agent architecture
Modular backend system design
Low-latency system thinking
Basic conversational AI engineering
👨‍💻 Author

Venkatasailakshmi Bonnada
