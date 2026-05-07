import json

from app.agents.intent_agent import IntentAgent
from app.agents.emotion_agent import EmotionAgent
from app.agents.refund_agent import RefundAgent
from app.agents.ticket_agent import TicketAgent

intent_agent = IntentAgent()
emotion_agent = EmotionAgent()
refund_agent = RefundAgent()
ticket_agent = TicketAgent()

class Orchestrator:

    async def handle(self, user_id, message):

        intent_result = await intent_agent.run(message)
        emotion_result = await emotion_agent.run(message)

        intent_data = json.loads(intent_result)
        emotion_data = json.loads(emotion_result)

        intent = intent_data["intent"]

        if emotion_data["risk_level"] == "high":

            ticket = await ticket_agent.create_ticket(
                user_id=user_id,
                category="投诉升级",
                content=message
            )

            return {
                "type": "human_escalation",
                "ticket": ticket
            }

        if intent == "退款申请":

            result = await refund_agent.run(
                order_id="TEST_ORDER_001",
                reason=message
            )

            return result

        if intent == "订单查询":
            return {
                "reply": "您的订单已发货，预计48小时送达。"
            }

        return {
            "reply": "您好，请问有什么可以帮您？"
        }