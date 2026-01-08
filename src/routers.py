from fastapi import APIRouter

from src.init import weather_client

router = APIRouter(prefix="/weather")

@router.get("{query}")
async def get_current_weather(query: str):
    return await weather_client.get_weather(query=query)