from fastapi import FastAPI
from routers.country_router import router as country_router

app = FastAPI(
    title="Python Api example",
    version="1.1",
    description="Python Api implementáció"
)

# router hozzáadása
app.include_router(country_router)


# Fejlesztői futtatás (uvicorn-nal)
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
