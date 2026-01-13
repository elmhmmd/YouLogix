from fastapi import HTTPException, Request, status
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from app.utils.logger import get_logger

logger = get_logger(__name__)


class YouLogiXException(Exception):
    """Base exception for YouLogiX application"""

    def __init__(self, message: str, status_code: int = 500):
        self.message = message
        self.status_code = status_code
        super().__init__(self.message)


class NotFoundException(YouLogiXException):
    """Exception raised when a resource is not found"""

    def __init__(self, resource: str, resource_id: int):
        message = f"{resource} with id {resource_id} not found"
        super().__init__(message, status_code=404)


class ValidationException(YouLogiXException):
    """Exception raised for validation errors"""

    def __init__(self, message: str):
        super().__init__(message, status_code=400)


class DatabaseException(YouLogiXException):
    """Exception raised for database errors"""

    def __init__(self, message: str):
        super().__init__(message, status_code=500)


async def youlogix_exception_handler(request: Request, exc: YouLogiXException):
    """Handle custom YouLogiX exceptions"""
    logger.error(f"YouLogiX Exception: {exc.message} - Path: {request.url.path}")
    return JSONResponse(
        status_code=exc.status_code,
        content={"detail": exc.message, "path": str(request.url.path)},
    )


async def http_exception_handler(request: Request, exc: HTTPException):
    """Handle FastAPI HTTP exceptions"""
    logger.error(f"HTTP Exception: {exc.detail} - Status: {exc.status_code} - Path: {request.url.path}")
    return JSONResponse(
        status_code=exc.status_code,
        content={"detail": exc.detail, "path": str(request.url.path)},
    )


async def validation_exception_handler(request: Request, exc: RequestValidationError):
    """Handle Pydantic validation errors"""
    logger.error(f"Validation Error: {exc.errors()} - Path: {request.url.path}")
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content={
            "detail": "Validation error",
            "errors": exc.errors(),
            "path": str(request.url.path),
        },
    )


async def general_exception_handler(request: Request, exc: Exception):
    """Handle all other unhandled exceptions"""
    logger.exception(f"Unhandled Exception: {str(exc)} - Path: {request.url.path}")
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={
            "detail": "Internal server error",
            "message": str(exc),
            "path": str(request.url.path),
        },
    )
