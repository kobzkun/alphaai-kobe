# main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes.summarize import router as summarize_issue_endpoint
from routes.chat import router as chat_endpoint

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Replace with specific domains in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register routers
app.include_router(summarize_issue_endpoint)
app.include_router(chat_endpoint)

# Optional: Root path
@app.get("/")
def read_root():
    return {"message": "API is running"}
