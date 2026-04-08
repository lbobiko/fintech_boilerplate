from app.database import AsyncSessionLocal
from app.clients.stripe_client import StripeClient
from app.clients.airalo_client import AiraloClient


async def get_db():
    async with AsyncSessionLocal() as session:
        yield session

def get_stripe_client():
    return StripeClient()


def get_airalo_client():
    return AiraloClient()