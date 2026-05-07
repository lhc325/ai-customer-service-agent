from app.services.llm_service import LLMService

llm = LLMService()

EMOTION_PROMPT = """
分析用户情绪：

输出：
{
  "emotion": "angry",
  "risk_level": "high"
}
"""

class EmotionAgent:

    async def run(self, text: str):
        return await llm.chat(EMOTION_PROMPT, text)