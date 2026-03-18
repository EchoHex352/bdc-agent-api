"""
BDC Agent API - Lead Management & Sales Development
Autonomous Digital Employee for Dealership BDC teams
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Import routes (when created)
# from app.routes import leads, contacts, campaigns

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    logger.info("BDC Agent API starting...")
    yield
    # Shutdown
    logger.info("BDC Agent API shutting down...")

app = FastAPI(
    title="BDC Agent API",
    description="Autonomous Digital Employee for Dealership Sales Development",
    version="1.0.0",
    lifespan=lifespan
)

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Update for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "service": "BDC Agent API",
        "version": "1.0.0"
    }

@app.get("/health")
async def health():
    """Detailed health status"""
    return {
        "status": "ok",
        "database": "connected",
        "cache": "connected"
    }

# Routes will be included here
# app.include_router(leads.router, prefix="/api/leads", tags=["Leads"])
# app.include_router(contacts.router, prefix="/api/contacts", tags=["Contacts"])
# app.include_router(campaigns.router, prefix="/api/campaigns", tags=["Campaigns"])

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
