from src.config import settings
from src.http_client import WEATHERHTTPClient

weather_client = WEATHERHTTPClient(
    base_url="https://api.weatherstack.com",
    api_key=settings.WEATHER_API_KEY,
)
