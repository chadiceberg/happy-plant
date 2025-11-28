from fastapi import FastAPI

app = FastAPI(title="Happy Plant API")

@app.get("/health")
async def health_check():
    return {"status": "ok"}
