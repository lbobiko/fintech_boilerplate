import httpx
from app.config import settings


class AiraloClient:
    def __init__(self):
        self.base_url = "https://sandbox-partners-api.airalo.com/v2"
        self.api_key = settings.AIRALO_API_KEY
        self.api_secret = settings.AIRALO_API_SECRET

    async def get_packages(self):
        async with httpx.AsyncClient() as client:
            response = await client.get(
                f"{self.base_url}/packages",
                headers={
                    "Accept": "application/json"
                }
            )

            return response.json()