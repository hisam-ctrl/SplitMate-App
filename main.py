from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import auth, groups, bills, balance, roast
from app.database import engine, Base
from app.config import settings

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="SplitMate API",
    description="Bill splitting API with sarcastic roasts",
    version="0.1.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routes
app.include_router(auth.router, prefix="/api/auth", tags=["auth"])
app.include_router(groups.router, prefix="/api/groups", tags=["groups"])
app.include_router(bills.router, prefix="/api/bills", tags=["bills"])
app.include_router(balance.router, prefix="/api/balance", tags=["balance"])
app.include_router(roast.router, prefix="/api/roast", tags=["roast"])

@app.get("/")
async def root():
    return {"message": "Welcome to SplitMate API! 💸😏"}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)