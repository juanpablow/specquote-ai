from fastapi import FastAPI

from specquote.api.health import router as health_router

app = FastAPI(title="SpecQuote AI")
app.include_router(health_router)
