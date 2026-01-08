import uvicorn

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from src.routers import router as weather_router

app = FastAPI(title="Weather API", version="1.0", summary="Weather API")

app.include_router(weather_router)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["127.0.0.1:8000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


def main():
    uvicorn.run(app, port=8000)

if __name__ == "__main__":
    main()