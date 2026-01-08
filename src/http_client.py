from aiohttp import ClientSession



class HTTPClient:
    def __init__(self, base_url: str, api_key: str):
        self.base_url = base_url
        self.api_key = api_key
        self._session = None

    async def create_session(self):
        if self._session is None or self._session.closed:
            self._session = ClientSession(base_url=self.base_url, headers={'access_key': self.api_key})
        return self._session

    async def session_close(self):
        if self._session and not self._session.closed:
            await self._session.close()




class WEATHERHTTPClient(HTTPClient):
    async def get_weather(self, query: str):
        session = await self.create_session()
        async with session.get(
                "/current",
                params={"access_key": self.api_key, "query": query}) as response:
            result = await response.json()
            return {"temperature": result["current"]["temperature"],
                    "feelslike": result["current"]["feelslike"],
                    "wind_speed": result["current"]["wind_speed"],
                    "wind_dir": result["current"]["wind_dir"],
                    "uv_index": result["current"]["uv_index"],
                    "precip": result["current"]["precip"],
                    "pressure": result["current"]["pressure"],
                    "weather_icons": result["current"]["weather_icons"],
                    }




