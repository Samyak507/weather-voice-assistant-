# Weather Voice Assistant – LiveKit Agents

This project is a voice-based weather assistant built using:
- LiveKit Agents Framework
- OpenAI Realtime Model
- OpenWeatherMap API

## Features
✔ Speak to ask weather  
✔ Fetches real-time temperature & conditions  
✔ Automatic city extraction  
✔ Voice responses  
✔ Error handling  

## Setup Instructions

### 1. Clone the repo
git clone https://github.com/yourusername/weather-voice-agent
cd weather-voice-agent

### 2. Install dependencies
pip install -r requirements.txt

### 3. Add environment variables
Create a `.env` file:

LIVEKIT_API_KEY=xxxxx
LIVEKIT_API_SECRET=xxxxx
OPENAI_API_KEY=xxxxx
WEATHER_API_KEY=xxxxx

### 4. Start a LiveKit Server
Use Cloud or Docker:
docker run -p 7880:7880 livekit/livekit-server \
   --dev \
   --sample-api-key 'devkey' \
   --sample-api-secret 'devsecret'

### 4. Run the Voice Agent
python agent.py dev


### 5.  Test in the Playground
Once the agent is running, you need a frontend interface to speak to it.

Open the LiveKit Agents Playground in your browser.

Connect to your LiveKit instance:

If prompted, log in with your LiveKit credentials or paste your LIVEKIT_URL and Token.

Ensure the "Room" name matches what your agent is connected to (usually auto-detected).

Click "Connect" (Microphone permission required).

Speak: "Hey, what is the weather in New York right now?"

Listen: The agent will fetch the real temperature from OpenWeatherMap and reply.



### 6. Speak:
"What's the weather in Mumbai?"
"Will it rain in Pune tomorrow?"


