# YouLogiX - Delivery Management System

A complete logistics delivery management API



## 🎯 Project Overview

YouLogiX is a centralized API system that modernizes and automates logistics operations

## 🏗️ Tech Stack

- **FastAPI** - Modern REST API framework
- **PostgreSQL** - Relational database
- **SQLAlchemy** - ORM for database interactions
- **Pydantic** - Data validation and serialization
- **Docker & Docker Compose** - Full containerization
- **Pytest** - Comprehensive test suite (35 passing tests)
- **Logging** - Application event tracking
- **Centralized Exception Handling** - Robust error management

## 📋 Implemented Features

### Core Entities (All with Full CRUD)

1. **Zone** - Delivery zones organized by postal code
2. **User Types** (Joined Table Inheritance):
   - ClientExpéditeur (Sender clients)
   - Destinataire (Recipients)
   - Livreur (Delivery personnel)
   - GestionnaireLogistique (Logistics managers)
3. **Colis** (Parcels) - With full lifecycle tracking
4. **HistoriqueStatut** - Complete status change history

### Special Features

✅ **Logging System**
- Request/response logging with timestamps
- File-based logging (`logs/youlogix.log`)
- Console logging for development

✅ **Centralized Exception Handling**
- Custom exception classes
- Automatic error logging
- Consistent error responses across API

✅ **User-Specific Endpoints** (Per User Stories)
- `GET /clients-expediteurs/{id}/colis` - Client's sent parcels
- `GET /destinataires/{id}/colis` - Recipient's incoming parcels
- `GET /livreurs/{id}/colis` - Delivery person's assigned parcels

✅ **Advanced Colis Management**
- Filter by status (créé, collecté, en stock, en transit, livré)
- Filter by zone
- Assign parcels to delivery personnel
- Update parcel status with history tracking

✅ **Full Dockerization**
- Application containerized in Docker
- PostgreSQL in separate container
- Docker Compose orchestration with health checks
- Network isolation

## 📊 Test Coverage

**35 Tests - All Passing ✅**

- 8 Zone API tests
- 5 ClientExpéditeur API tests
- 5 Livreur API tests
- 7 Colis API tests
- 5 HistoriqueStatut API tests
- 5 User-specific colis endpoint tests

## 🚀 Quick Start

### Option 1: Docker (Recommended)

```bash
# Build and start all services
docker-compose up --build

# API available at http://localhost:8000
# Swagger docs at http://localhost:8000/docs
```

### Option 2: Local Development

```bash
# 1. Start PostgreSQL only
docker-compose up db -d

# 2. Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the API
uvicorn main:app --reload

# API available at http://localhost:8000
```

### Run Tests

```bash
source venv/bin/activate
pytest tests/ -v
```

## 📚 API Documentation

### Interactive Docs
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

### Main Endpoints

#### Zones
- `POST /zones/` - Create zone
- `GET /zones/` - List all zones
- `GET /zones/{id}` - Get zone details
- `PUT /zones/{id}` - Update zone
- `DELETE /zones/{id}` - Delete zone

#### Clients Expéditeurs (Senders)
- `POST /clients-expediteurs/` - Create client
- `GET /clients-expediteurs/` - List clients
- `GET /clients-expediteurs/{id}` - Get client
- `GET /clients-expediteurs/{id}/colis` - **Get client's sent parcels**
- `PUT /clients-expediteurs/{id}` - Update client
- `DELETE /clients-expediteurs/{id}` - Delete client

#### Destinataires (Recipients)
- `POST /destinataires/` - Create recipient
- `GET /destinataires/` - List recipients
- `GET /destinataires/{id}` - Get recipient
- `GET /destinataires/{id}/colis` - **Get recipient's parcels**
- `PUT /destinataires/{id}` - Update recipient
- `DELETE /destinataires/{id}` - Delete recipient

#### Livreurs (Delivery Personnel)
- `POST /livreurs/` - Create delivery person
- `GET /livreurs/` - List delivery personnel
- `GET /livreurs/{id}` - Get delivery person
- `GET /livreurs/{id}/colis` - **Get assigned parcels**
- `PUT /livreurs/{id}` - Update delivery person
- `DELETE /livreurs/{id}` - Delete delivery person

#### Gestionnaires Logistiques (Logistics Managers)
- `POST /gestionnaires-logistiques/` - Create manager
- `GET /gestionnaires-logistiques/` - List managers
- `GET /gestionnaires-logistiques/{id}` - Get manager
- `PUT /gestionnaires-logistiques/{id}` - Update manager
- `DELETE /gestionnaires-logistiques/{id}` - Delete manager

#### Colis (Parcels)
- `POST /colis/` - Create parcel
- `GET /colis/` - List parcels (supports `?statut=` and `?zone_id=` filters)
- `GET /colis/{id}` - Get parcel details
- `PUT /colis/{id}` - Update parcel
- `PUT /colis/{id}/assign` - **Assign to delivery person**
- `PUT /colis/{id}/statut` - **Update parcel status**
- `DELETE /colis/{id}` - Delete parcel

#### Historique Statuts (Status History)
- `POST /historique-statuts/` - Create status entry
- `GET /historique-statuts/` - List all history
- `GET /historique-statuts/{id}` - Get specific entry
- `GET /historique-statuts/colis/{colis_id}` - **Get parcel's complete history**

## 🗂️ Project Structure

```
YouLogiX/
├── app/
│   ├── config/
│   │   ├── database.py          # Database connection & session
│   │   └── settings.py          # Environment configuration
│   ├── models/                  # SQLAlchemy models
│   │   ├── zone.py
│   │   ├── user.py             # Base + all user types
│   │   ├── colis.py
│   │   └── historique_statut.py
│   ├── schemas/                 # Pydantic schemas
│   │   ├── zone.py
│   │   ├── user.py
│   │   ├── colis.py
│   │   └── historique_statut.py
│   ├── controllers/             # Business logic layer
│   │   ├── zone_controller.py
│   │   ├── client_expediteur_controller.py
│   │   ├── destinataire_controller.py
│   │   ├── livreur_controller.py
│   │   ├── gestionnaire_logistique_controller.py
│   │   ├── colis_controller.py
│   │   └── historique_statut_controller.py
│   ├── routes/                  # API endpoints
│   │   ├── zone_routes.py
│   │   ├── client_expediteur_routes.py
│   │   ├── destinataire_routes.py
│   │   ├── livreur_routes.py
│   │   ├── gestionnaire_logistique_routes.py
│   │   ├── colis_routes.py
│   │   └── historique_statut_routes.py
│   └── utils/
│       ├── logger.py            # Logging configuration
│       └── exceptions.py        # Custom exceptions & handlers
├── tests/                       # 35 passing tests
│   ├── conftest.py
│   ├── test_zone.py
│   ├── test_client_expediteur.py
│   ├── test_livreur.py
│   ├── test_colis.py
│   ├── test_historique_statut.py
│   └── test_user_colis_endpoints.py
├── logs/                        # Application logs (auto-created)
├── docker-compose.yml           # Full orchestration
├── Dockerfile                   # API containerization
├── main.py                      # FastAPI application
├── requirements.txt             # Python dependencies
├── .env                        # Environment variables
└── README.md                    # This file
```

## 🗄️ Database Schema

The application uses **Joined Table Inheritance** for user types:
- Base `users` table with common fields
- Separate tables for each user type (clients_expediteurs, destinataires, livreurs, gestionnaires_logistiques)
- Foreign key relationships linking all entities

### Parcel Statuses
- `créé` - Created
- `collecté` - Collected
- `en stock` - In warehouse
- `en transit` - In transit
- `livré` - Delivered

## 🔧 Configuration

Environment variables (`.env`):
```env
POSTGRES_USER=youlogix
POSTGRES_PASSWORD=youlogix123
POSTGRES_DB=youlogix_db
POSTGRES_HOST=localhost  # or 'db' when using Docker
POSTGRES_PORT=5433       # 5432 inside Docker network
DATABASE_URL=postgresql://youlogix:youlogix123@localhost:5433/youlogix_db
```

## 📝 Architecture Highlights

✅ **Layered Architecture**
- Models (SQLAlchemy ORM)
- Controllers (Business Logic)
- Routes (API Endpoints)

✅ **Centralized Exception Handling**
- Custom exception classes
- Global exception handlers
- Automatic logging of errors

✅ **Logging System**
- HTTP request/response logging
- Application event logging
- File-based persistence

✅ **Best Practices**
- Pydantic validation on all inputs
- Proper HTTP status codes
- RESTful API design
- Comprehensive test coverage
- Docker containerization
- Environment-based configuration

## 🎯 User Stories Implementation

### Client Expéditeur ✅
- ✅ Create delivery requests → `POST /colis/`
- ✅ View sent parcels → `GET /clients-expediteurs/{id}/colis`

### Destinataire ✅
- ✅ Check incoming parcels → `GET /destinataires/{id}/colis`

### Livreur ✅
- ✅ View assigned parcels → `GET /livreurs/{id}/colis`
- ✅ Update parcel status → `PUT /colis/{id}/statut`

### Gestionnaire Logistique ✅
- ✅ Create parcels → `POST /colis/`
- ✅ View all parcels → `GET /colis/`
- ✅ Assign to delivery personnel → `PUT /colis/{id}/assign`
- ✅ Filter by status/zone → `GET /colis/?statut=...&zone_id=...`
- ✅ Modify/delete parcels → `PUT/DELETE /colis/{id}`

## 🐳 Docker Commands

```bash
# Start all services
docker-compose up -d

# View logs
docker-compose logs -f api

# Stop all services
docker-compose down

# Rebuild and restart
docker-compose up --build

# Remove volumes (reset database)
docker-compose down -v
```

## 🧪 Testing

```bash
# Run all tests
pytest tests/ -v

# Run specific test file
pytest tests/test_colis.py -v

# Run with coverage
pytest tests/ --cov=app --cov-report=html
```
