from fastapi import FastAPI, Request
from app.models import CICDPayload
from app.parser import parse_payload
from app.notifier import send_discord_alert

app = FastAPI()

@app.get("/")
def root():
    return {
        "message": "CI/CD Monitor Bot is running"
    }

@app.post("/webhook")
async def webhook(payload: CICDPayload):
    parsed = parse_payload(payload)

    print("\n===== EVENT RECEIVED =====")
    print(parsed)
    print("==========================\n")

    send_discord_alert(parsed)

    return {
        "status": "received",
        "data": parsed
    }