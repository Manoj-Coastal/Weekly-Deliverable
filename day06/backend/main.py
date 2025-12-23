from dotenv import load_dotenv
load_dotenv()
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from models import ContactForm
from email_service import send_email

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/contact")
def contact(data: ContactForm):
    try:
        # Email to YOU
        send_email(
            "manoakil12@gmail.com",
            "New Portfolio Contact",
            f"Name: {data.name}\nEmail: {data.email}\n\nMessage:\n{data.message}"
        )

        # Thank-you email to USER
        send_email(
            data.email,
            "Thanks for contacting me",
            "Thank you for reaching out. I will get back to you soon."
        )

        return {"status": "success"}

    except Exception as e:
        print("EMAIL ERROR:", e)
        raise HTTPException(status_code=500, detail=str(e))
