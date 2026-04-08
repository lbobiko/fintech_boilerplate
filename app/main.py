from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.dependencies import get_stripe_client, get_airalo_client

from app.database import engine, Base
from app.dependencies import get_db
from app.models import User, Transaction
from app.schemas import UserCreate, UserRead, TransactionCreate, TransactionRead

app = FastAPI(
    title="Asynchroniczny Ekosystem FinTech",
    version="0.1.0",
    description="Boilerplate FastAPI do integracji bazy danych, Stripe Sandbox i Airalo API."
)


@app.on_event("startup")
async def on_startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


@app.get("/")
async def root():
    return {"message": "FinTech boilerplate działa poprawnie"}


@app.post("/users", response_model=UserRead)
async def create_user(user_data: UserCreate, db: AsyncSession = Depends(get_db)):
    user = User(
        email=user_data.email,
        stripe_customer_id=user_data.stripe_customer_id
    )
    db.add(user)
    await db.commit()
    await db.refresh(user)
    return user


@app.get("/users", response_model=list[UserRead])
async def get_users(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(User))
    users = result.scalars().all()
    return users


@app.post("/transactions", response_model=TransactionRead)
async def create_transaction(
    transaction_data: TransactionCreate,
    db: AsyncSession = Depends(get_db)
):
    # sprawdź czy user istnieje
    result = await db.execute(select(User).where(User.id == transaction_data.user_id))
    user = result.scalar_one_or_none()

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    transaction = Transaction(
        user_id=transaction_data.user_id,
        amount=transaction_data.amount,
        status=transaction_data.status.value
    )

    db.add(transaction)
    await db.commit()
    await db.refresh(transaction)
    return transaction


@app.get("/transactions", response_model=list[TransactionRead])
async def get_transactions(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Transaction))
    transactions = result.scalars().all()
    return transactions

@app.get("/health")
async def health_check(
    db: AsyncSession = Depends(get_db),
    stripe_client: StripeClient = Depends(get_stripe_client)
):
    db_status = "unknown"
    stripe_status = "unknown"

    try:
        await db.execute(select(1))
        db_status = "connected"
    except Exception:
        db_status = "disconnected"

    try:
        # test Stripe
        await stripe_client.create_payment_intent(100)
        stripe_status = "ok"
    except Exception:
        stripe_status = "error"

    return {
        "status": "ok" if db_status == "connected" else "error",
        "database": db_status,
        "stripe": stripe_status
    }

@app.post("/payments/create-intent")
async def create_payment_intent(
    amount: int,
    stripe_client: StripeClient = Depends(get_stripe_client)
):
    result = await stripe_client.create_payment_intent(amount)
    return result

@app.get("/airalo/packages")
async def get_airalo_packages(
    airalo_client: AiraloClient = Depends(get_airalo_client)
):
    result = await airalo_client.get_packages()
    return result