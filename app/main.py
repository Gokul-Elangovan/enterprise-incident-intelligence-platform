from fastapi import FastAPI
from app.health import router
from app.config import Settings
import uvicorn
app=FastAPI( 
)


app.include_router(router)
settings=Settings()
print(settings.DB_Password)

@app.get("/")
async def home():
    return "Application Started"


