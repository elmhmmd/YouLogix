from fastapi import FastAPI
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

app = FastAPI(title="YouLogiX API", version="1.0.0")

app.include_router(zone_routes.router)
app.include_router(client_expediteur_routes.router)
app.include_router(destinataire_routes.router)
app.include_router(livreur_routes.router)
app.include_router(gestionnaire_logistique_routes.router)
app.include_router(colis_routes.router)
app.include_router(historique_statut_routes.router)


@app.on_event("startup")
def startup():
    Base.metadata.create_all(bind=engine)


@app.get("/")
def root():
    return {"message": "YouLogiX API is running"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}
