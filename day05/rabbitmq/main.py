from fastapi import FastAPI
from producer import send_message

app = FastAPI()

@app.post("/register")
def register():
    send_message("Send welcome email")
    return {"status": "Message sent to queue"}
