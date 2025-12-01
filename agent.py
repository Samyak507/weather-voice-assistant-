import logging
import os
import random
from dotenv import load_dotenv

from livekit.agents import (
    AgentServer,
    AgentSession,
    JobContext,
    cli,
    function_tool,
    RunContext,
    Agent,
)
from livekit.plugins import google

# Load environment variables
load_dotenv(".env")

logger = logging.getLogger("weather-agent")
logger.setLevel(logging.INFO)

class WeatherAssistant(Agent):
    def __init__(self) -> None:
        super().__init__(
            instructions="""You are a helpful and friendly weather assistant. 
            When a user asks for the weather, use the 'get_weather' tool to check it.
            Keep your responses concise and conversational.""",
        )

    @function_tool
    async def get_weather(self, ctx: RunContext, city: str):
        """
        Get the current weather for a specific city.
        Args:
            city: The name of the city (e.g. "London", "New York").
        """
        logger.info(f"Looking up weather for {city}")
        # Mock data
        temp = random.randint(15, 30)
        conditions = random.choice(["sunny", "cloudy", "rainy", "windy"])
        return f"The weather in {city} is {conditions} with a temperature of {temp} degrees Celsius."

server = AgentServer()

@server.rtc_session()
async def my_agent(ctx: JobContext):
    ctx.log_context_fields = {"room": ctx.room.name}
    
    # 1. Connect to the room
    await ctx.connect()
    
    # 2. Wait for participant (useful for logging, but we don't pass it to start)
    participant = await ctx.wait_for_participant()
    logger.info(f"Participant joined: {participant.identity}")

    # 3. Configure the Gemini Realtime Model
    model = google.beta.realtime.RealtimeModel(
        api_key=os.environ.get("GEMINI_API_KEY"),
        voice="Puck",
        instructions="You are a helpful weather assistant."
    )

    session = AgentSession(
        llm=model,
    )

    # 4. Start the session (REMOVED 'participant' argument)
    await session.start(
        agent=WeatherAssistant(),
        room=ctx.room
    )

if __name__ == "__main__":
    cli.run_app(server)