from fastapi import FastAPI, Request
from pydantic import BaseModel
from bot_logic import process_message
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="Lange Plumbing & Fire Protection Chatbot")

class WebhookPayload(BaseModel):
    message: str
    user_id: str = "anonymous"

@app.get("/")
def read_root():
    return {"status": "Chatbot Webhook Server is Running"}

@app.post("/webhook")
async def webhook_handler(payload: WebhookPayload):
    """
    Endpoint to receive incoming messages and process them through the bot logic.
    """
    user_message = payload.message
    logger.info(f"Received message from {payload.user_id}: '{user_message}'")

    # Process the message
    reply = process_message(user_message)

    logger.info(f"Sending reply: '{reply}'")
    return {"reply": reply}

if __name__ == "__main__":
    import uvicorn
    # This runs the app locally for testing
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
