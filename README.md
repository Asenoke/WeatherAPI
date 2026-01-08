# Weather API — Brief Description

**Weather API** is a minimalist REST API built with **FastAPI** that provides real-time weather data for any city or region. The API integrates with the external Weatherstack service to fetch current weather information.

## Key Features:
- **Current Weather**: Retrieves essential weather metrics for a specified location
- **Structured Data**: Returns key parameters including temperature, feels-like temperature, wind speed and direction, UV index, precipitation, pressure, and weather icons
- **Simple Interface**: Just specify a city or region name in the request
- **Asynchronous Architecture**: Utilizes aiohttp for efficient HTTP requests
- **Auto-generated Documentation**: Includes Swagger UI and ReDoc documentation

## Example Usage:
- `GET /weather/New York` — returns current weather in New York
- `GET /weather/London` — returns current weather in London

## Tech Stack:
- **FastAPI** — API framework
- **aiohttp** — asynchronous HTTP client
- **Pydantic Settings** — configuration management
- **CORS middleware** — cross-origin request support

The API is designed for integration into applications requiring quick access to up-to-date weather data with low latency and a simple response format.