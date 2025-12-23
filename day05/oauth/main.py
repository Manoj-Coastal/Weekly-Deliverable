from fastapi import FastAPI, Request
from oauth import login, callback

app = FastAPI()

@app.get("/login")
async def google_login(request: Request):
    return await login(request)

@app.get("/auth")
async def auth_callback(request: Request):
    return await callback(request)
