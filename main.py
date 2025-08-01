from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes import portfolio, analyze, general

app = FastAPI(
    title="AI Financial Analyst API",
    description="Backend API for AI-powered financial analysis platform",
    version="1.0.0"
)

# Configure CORS for frontend communication
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3001"],  # Your React frontend
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(portfolio.router, prefix="/api", tags=["portfolio"])
app.include_router(analyze.router, prefix="/api", tags=["analyze"])
app.include_router(general.router, prefix="/api", tags=["general"])

@app.get("/")
async def root():
    return {"message": "AI Financial Analyst API", "status": "running"}

@app.get("/health")
async def health_check():
    return {"status": "healthy", "service": "ai-financial-analyst-api"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000) 