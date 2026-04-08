import httpx
from app.config import settings


class StripeClient:
    def __init__(self):
        self.base_url = "https://api.stripe.com/v1"
        self.api_key = settings.STRIPE_SECRET_KEY_SANDBOX

    async def create_payment_intent(self, amount: int, currency: str = "usd"):
        async with httpx.AsyncClient() as client:
            response = await client.post(
                f"{self.base_url}/payment_intents",
                data={
                    "amount": amount,
                    "currency": currency,
                },
                auth=(self.api_key, "")
            )

            return response.json()