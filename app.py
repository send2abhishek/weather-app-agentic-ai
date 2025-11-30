from pydantic import BaseModel
from pydantic_ai import Agent, RunContext,NativeOutput
from pydantic_ai.providers.ollama import OllamaProvider
from pydantic_ai.settings import ModelSettings
from pydantic_ai.models.openai import OpenAIChatModel
from config import settings

from utils import find_weather





class WeatherForecast(BaseModel):
    conditions: str
    description: str
    temp: float

class City(BaseModel):
    name: str



ollama_model = OpenAIChatModel(
    model_name="llama3.1:latest",
    provider=OllamaProvider(base_url="http://localhost:11434/v1"),
)

weather_agent = Agent(
    model=ollama_model,
    model_settings=ModelSettings(temperature=0.2),
    output_type=str,
    system_prompt="You are a weather helpful assistant. Use the 'get_weather_forecast' tool to find current weather conditions for any city. Provide clean and friendly answers",
)

# weather forecast tool
@weather_agent.tool
def get_weather_forecast(ctx: RunContext,city: str) -> WeatherForecast:
    """
    Returns current weather conditions for a city using weather API
    """
    result = find_weather(city)
    return WeatherForecast(
        conditions=result["conditions"],
        description=result["description"],
        temp=result["temp"],
    )



agent_response = weather_agent.run_sync("what is the weather in bangalore ?")
print(agent_response.output)