from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.api.routes_export import router as export_router
from backend.api.routes_requirements import router as requirements_router

app = FastAPI(
    title="AI Test Case Generator",
    description="Convert requirements into structured test suites",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(requirements_router, prefix="/api/v1", tags=["requirements"])
app.include_router(export_router, prefix="/api/v1", tags=["export"])


@app.get("/health")
def health():
    return {"status": "ok"}
