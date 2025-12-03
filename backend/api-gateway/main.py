from fastapi import FastAPI, Request
import httpx

app = FastAPI(title="Yemsy API Gateway")

@app.get("/health")
async def health():
    return {"status": "running"}

@app.get("/auth/{path:path}")
async def auth_proxy(path: str, request: Request):
    async with httpx.AsyncClient() as client:
        res = await client.get(f"http://localhost:8001/{path}")
        return res.json()
