import json
from app.services.llm_service import LLMService
from app.services.erp_service import ERPService
from app.services.vector_service import VectorService

llm = LLMService()
vector_db = VectorService()
erp = ERPService()

REFUND_PROMPT = """
你是退款审核Agent。

请综合：
1. 企业退款规则
2. 用户订单状态
3. 用户投诉原因

判断是否允许退款。

输出：
{
    "approved": true,
    "reason": "",
    "refund_amount": 199
}
"""

class RefundAgent:

    async def run(self, order_id: str, reason: str):

        rules = await vector_db.search(reason)

        user_input = f"""
订单号:{order_id}
退款原因:{reason}
规则:{rules}
"""

        result = await llm.chat(
            REFUND_PROMPT,
            user_input
        )

        data = json.loads(result)

        if data["approved"]:
            refund_result = await erp.refund(
                order_id,
                data["refund_amount"]
            )

            data["erp_result"] = refund_result

        return data