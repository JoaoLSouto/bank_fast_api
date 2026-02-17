from contextlib import asynccontextmanager

from fastapi import FastAPI, Request, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from src.controllers import auth, account, transaction
from src.database import database, engine, metadata
from src.exceptions import InsufficientBalanceError, AccountNotFoundError


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    metadata.create_all(engine)
    await database.connect()
    yield
    # Shutdown
    await database.disconnect()


tags_metadata = [
    {
        "name": "auth",
        "description": "Operations for authentication and user registration.",
    },
    {
        "name": "account",
        "description": "Operations to manage accounts and view statements.",
    },
    {
        "name": "transaction",
        "description": "Operations to perform deposits and withdrawals.",
    },
]


app = FastAPI(
    title="Async Banking API",
    version="1.0.0",
    summary="Microservice to manage deposits and withdrawals from current accounts.",
    description="""
Async Banking API is a microservice for recording current account transactions. 💸💰

## Authentication

* **Register users**.
* **Login and get JWT token**.

## Account

* **Create accounts**.
* **List accounts**.
* **View account statement with transactions**.

## Transaction

* **Perform deposits**.
* **Perform withdrawals**.
""",
    openapi_tags=tags_metadata,
    lifespan=lifespan,
)

# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Exception handlers
@app.exception_handler(InsufficientBalanceError)
async def insufficient_balance_exception_handler(
    request: Request, exc: InsufficientBalanceError
):
    return JSONResponse(
        status_code=status.HTTP_400_BAD_REQUEST,
        content={"detail": str(exc)},
    )


@app.exception_handler(AccountNotFoundError)
async def account_not_found_exception_handler(
    request: Request, exc: AccountNotFoundError
):
    return JSONResponse(
        status_code=status.HTTP_404_NOT_FOUND,
        content={"detail": str(exc)},
    )


# Include routers
app.include_router(auth.router)
app.include_router(account.router)
app.include_router(transaction.router)


@app.get("/", tags=["health"])
async def root() -> dict:
    """Health check endpoint."""
    return {"message": "Async Banking API is running 🚀"}
