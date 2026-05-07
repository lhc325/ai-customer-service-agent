from app.services.llm_service import LLMService

llm = LLMService()

INTENT_PROMPT = """
你是企业级客服意图识别Agent。

请分析用户输入属于以下哪种意图：

1. 售前咨询
2. 退款申请
3. 订单查询
4. 投诉
5. 人工转接

输出JSON：
{
  "intent": "",
  "confidence": 0.95
}
"""

class IntentAgent:

    async def run(self, text: str):
        result = await llm.chat(INTENT_PROMPT, text)
        return result