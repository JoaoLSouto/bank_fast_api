from fastapi import APIRouter, Depends, HTTPException, status

from src.schemas.transaction import TransactionIn
from src.security import login_required
from src.services.account import AccountService
from src.services.transaction import TransactionService
from src.services.user import UserService
from src.views.transaction import TransactionOut
from src.exceptions import InsufficientBalanceError

router = APIRouter(
    prefix="/transactions", tags=["transaction"], dependencies=[Depends(login_required)]
)

account_service = AccountService()
tx_service = TransactionService()
user_service = UserService()


@router.post(
    "/accounts/{account_id}",
    status_code=status.HTTP_201_CREATED,
    response_model=TransactionOut,
)
async def create_transaction(
    account_id: int, payload: TransactionIn, username: str = Depends(login_required)
) -> TransactionOut:
    """Create a new transaction (deposit or withdrawal)."""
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

    try:
        transaction = await tx_service.create(
            account_id, payload.type, float(payload.amount)
        )
    except InsufficientBalanceError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Insufficient balance for withdrawal",
        )
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

    return TransactionOut.model_validate(transaction)
