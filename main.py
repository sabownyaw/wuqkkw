from fastapi import FastAPI, Request
import httpx
import os
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

@app.post("/v1/chat/completions")
async def proxy(request: Request):
    body = await request.json()
    if not OPENROUTER_API_KEY:
        return JSONResponse({"error": "OPENROUTER_API_KEY missing"}, status_code=500)

    async with httpx.AsyncClient(timeout=60) as client:
        r = await client.post(
            "https://openrouter.ai/api/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {OPENROUTER_API_KEY}",
                "Content-Type": "application/json",
            },
            json=body
        )
    return JSONResponse(content=r.json(), status_code=r.status_code)
