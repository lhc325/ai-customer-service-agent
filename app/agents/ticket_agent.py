from app.services.ticket_service import TicketService

service = TicketService()

class TicketAgent:

    async def create_ticket(
        self,
        user_id,
        category,
        content
    ):

        return await service.create(
            {
                "user_id": user_id,
                "category": category,
                "content": content,
                "priority": "high"
            }
        )