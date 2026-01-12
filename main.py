from fastapi import FastAPI
from app.config.database import engine, Base

app = FastAPI(title="YouLogiX API", version="1.0.0")


@app.on_event("startup")
def startup():
    Base.metadata.create_all(bind=engine)


@app.get("/")
def root():
    return {"message": "YouLogiX API is running"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}
