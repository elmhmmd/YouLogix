from fastapi import FastAPI, Request, HTTPException
from fastapi.exceptions import RequestValidationError
from app.config.database import engine, Base
from app.routes import (
    zone_routes,
    client_expediteur_routes,
    destinataire_routes,
    livreur_routes,
    gestionnaire_logistique_routes,
    colis_routes,
    historique_statut_routes
)
from app.utils.logger import get_logger
from app.utils.exceptions import (
    YouLogiXException,
    youlogix_exception_handler,
    http_exception_handler,
    validation_exception_handler,
    general_exception_handler,
)
import time

logger = get_logger(__name__)

app = FastAPI(title="YouLogiX API", version="1.0.0")

# Register exception handlers
app.add_exception_handler(YouLogiXException, youlogix_exception_handler)
app.add_exception_handler(HTTPException, http_exception_handler)
app.add_exception_handler(RequestValidationError, validation_exception_handler)
app.add_exception_handler(Exception, general_exception_handler)


@app.middleware("http")
async def log_requests(request: Request, call_next):
    start_time = time.time()
    logger.info(f"Request: {request.method} {request.url.path}")

    response = await call_next(request)

    process_time = time.time() - start_time
    logger.info(f"Response: {request.method} {request.url.path} - Status: {response.status_code} - Time: {process_time:.4f}s")

    return response

app.include_router(zone_routes.router)
app.include_router(client_expediteur_routes.router)
app.include_router(destinataire_routes.router)
app.include_router(livreur_routes.router)
app.include_router(gestionnaire_logistique_routes.router)
app.include_router(colis_routes.router)
app.include_router(historique_statut_routes.router)


@app.on_event("startup")
def startup():
    logger.info("Starting YouLogiX API...")
    Base.metadata.create_all(bind=engine)
    logger.info("Database tables created successfully")
    logger.info("YouLogiX API started successfully")


@app.get("/")
def root():
    return {"message": "YouLogiX API is running"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}
