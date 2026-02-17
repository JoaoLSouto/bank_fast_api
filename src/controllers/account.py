from fastapi import APIRouter, Depends, HTTPException, status

from src.schemas.account import AccountIn
from src.security import login_required
from src.services.account import AccountService
from src.services.user import UserService
from src.services.transaction import TransactionService
from src.views.account import AccountOut, StatementOut, TransactionOut
from src.exceptions import AccountNotFoundError

router = APIRouter(
    prefix="/accounts", tags=["account"], dependencies=[Depends(login_required)]
)

account_service = AccountService()
user_service = UserService()
tx_service = TransactionService()


@router.post("/", status_code=status.HTTP_201_CREATED, response_model=AccountOut)
async def create_account(username: str = Depends(login_required)) -> AccountOut:
    """Create a new account for the authenticated user."""
    user = await user_service.get_by_username(username)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="User not found"
        )

    account = await account_service.create(user["id"])
    return AccountOut.model_validate(account)


@router.get("/", response_model=list[AccountOut])
async def list_accounts(
    limit: int = 10, skip: int = 0, username: str = Depends(login_required)
) -> list[AccountOut]:
    """List all accounts for the authenticated user."""
    user = await user_service.get_by_username(username)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="User not found"
        )

    accounts = await account_service.read_all(user["id"], limit=limit, skip=skip)
    return [AccountOut.model_validate(account) for account in accounts]


@router.get("/{account_id}/statement", response_model=StatementOut)
async def get_statement(
    account_id: int, username: str = Depends(login_required)
) -> StatementOut:
    """Get account statement with all transactions."""
    account = await account_service.read_by_id(account_id)
    if not account:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Account not found"
        )

    user = await user_service.get_by_username(username)
    if account["user_id"] != user["id"]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN, detail="Access denied"
        )

    transactions = await tx_service.read_all(account_id, limit=100, skip=0)
    return StatementOut(
        account=AccountOut.model_validate(account),
        transactions=[TransactionOut.model_validate(tx) for tx in transactions],
    )
