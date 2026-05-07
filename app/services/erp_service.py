import httpx
from app.config import settings

class ERPService:

    async def refund(self, order_id: str, amount: float):

        async with httpx.AsyncClient() as client:

            response = await client.post(
                f"{settings.ERP_API}/refund",
                json={
                    "order_id": order_id,
                    "amount": amount
                },
                headers={
                    "Authorization": f"Bearer {settings.ERP_TOKEN}"
                }
            )

            return response.json()