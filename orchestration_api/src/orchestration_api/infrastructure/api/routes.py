from fastapi import APIRouter, HTTPException, Depends
from dependency_injector.wiring import inject, Provide
from orchestration_api.application.use_cases.create_transaction import CreateTransaction
from orchestration_api.application.use_cases.list_transactions import ListTransactions
from orchestration_api.infrastructure.api.schemas import TransactionCreateSchema, TransactionResponseSchema
from orchestration_api.di import Container

router = APIRouter()

@router.post("/transactions", response_model=TransactionResponseSchema)
@inject
async def create_transaction(
    transaction: TransactionCreateSchema,
    create_transaction_use_case: CreateTransaction = Depends(Provide[Container.create_transaction_use_case])
): 
    try:
        return create_transaction_use_case.execute(transaction)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/transactions")
@inject
async def get_transactions(
    list_transactions_use_case: ListTransactions = Depends(Provide[Container.list_transactions_use_case])
):
    return list_transactions_use_case.execute()