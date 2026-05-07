import uuid

class TicketService:

    async def create(self, payload):

        ticket_id = str(uuid.uuid4())

        return {
            "ticket_id": ticket_id,
            "status": "created",
            "payload": payload
        }