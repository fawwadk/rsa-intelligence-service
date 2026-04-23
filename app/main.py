from fastapi import FastAPI
from app.routes import eta, ranking

app = FastAPI(title="Intelligence Service")

app.include_router(eta.router, prefix="/eta")
app.include_router(ranking.router, prefix="/ranking")

@app.get("/")
def health():
    return {"status": "intelligence service running"}