# routes/summarize.py
from fastapi import APIRouter, Header, HTTPException
from pydantic import BaseModel
from services.jira_summary import summarize_issue_by_key
import configparser

# Load config
config = configparser.ConfigParser()
config.read("config.conf")
EXPECTED_TOKEN = config["AUTH"]["token"]

router = APIRouter()

class IssueRequest(BaseModel):
    issue_key: str

@router.post("/summarize")
def summarize_issue(req: IssueRequest, authorization: str = Header(None)):
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Missing or invalid Authorization header")
    token = authorization.split("Bearer ")[1]
    if token != EXPECTED_TOKEN:
        raise HTTPException(status_code=403, detail="Invalid token")

    summary = summarize_issue_by_key(req.issue_key)
    return {"summary": summary}
