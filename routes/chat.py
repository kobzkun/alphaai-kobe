from fastapi import APIRouter, HTTPException, Header
import configparser
from services.chat_service import ChatService

# Load config
config = configparser.ConfigParser()
config.read("config.conf")
EXPECTED_TOKEN = config["AUTH"]["token"]

router = APIRouter()

# Initialize Chat Service
chat_service = ChatService()

@router.post("/chat/")
async def chat(question: str = '', authorization: str = Header(None)):
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Missing or invalid Authorization header")
    token = authorization.split("Bearer ")[1]
    if token != EXPECTED_TOKEN:
        raise HTTPException(status_code=403, detail="Invalid token")

    try:
        answer = chat_service.get_response(question)
        return {"answer": answer}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
