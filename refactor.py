import os
import shutil

ROOT = os.getcwd()

# =========================
# 创建目录
# =========================

dirs = [
    "app",
    "app/agents",
    "app/services",
    "app/routers",
    "app/core",
    "app/memory",
    "app/orchestrator"
]

for d in dirs:
    os.makedirs(d, exist_ok=True)

# =========================
# 创建 __init__.py
# =========================

for d in dirs:
    init_file = os.path.join(d, "__init__.py")

    with open(init_file, "w", encoding="utf-8") as f:
        pass

# =========================
# 文件移动映射
# =========================

moves = {
    "intent_agent.py": "app/agents/intent_agent.py",
    "emotion_agent.py": "app/agents/emotion_agent.py",
    "refund_agent.py": "app/agents/refund_agent.py",
    "ticket_agent.py": "app/agents/ticket_agent.py",

    "llm_service.py": "app/services/llm_service.py",
    "erp_service.py": "app/services/erp_service.py",
    "vector_service.py": "app/services/vector_service.py",
    "ticket_service.py": "app/services/ticket_service.py",

    "chat.py": "app/routers/chat.py",

    "config.py": "app/core/config.py",

    "memory.py": "app/memory/memory.py",

    "agents.py": "app/orchestrator/orchestrator.py",

    "main.py": "app/main.py"
}

# =========================
# 执行移动
# =========================

for src, dst in moves.items():

    src_path = os.path.join(ROOT, src)
    dst_path = os.path.join(ROOT, dst)

    if os.path.exists(src_path):

        shutil.move(src_path, dst_path)

        print(f"Moved: {src} -> {dst}")

# =========================
# 创建 Dockerfile
# =========================

dockerfile = """
FROM python:3.11

WORKDIR /app

COPY . .

RUN pip install --no-cache-dir -r requirements.txt

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
"""

with open("Dockerfile", "w", encoding="utf-8") as f:
    f.write(dockerfile.strip())

# =========================
# 创建 .env.example
# =========================

env_example = """
OPENAI_API_KEY=your_api_key
MODEL_NAME=gpt-4.1
REDIS_HOST=localhost
REDIS_PORT=6379
ERP_API=http://localhost:9000
ERP_TOKEN=demo_token
"""

with open(".env.example", "w", encoding="utf-8") as f:
    f.write(env_example.strip())

# =========================
# 重写 main.py
# =========================

main_content = '''
from fastapi import FastAPI
from app.routers.chat import router as chat_router

app = FastAPI(
    title="AI Customer Service Agent",
    version="1.0.0"
)

app.include_router(chat_router)

@app.get("/")
async def root():
    return {
        "status": "running",
        "system": "multi-agent-customer-service"
    }
'''

with open("app/main.py", "w", encoding="utf-8") as f:
    f.write(main_content.strip())

# =========================
# 重写 README
# =========================

readme = r"""
# AI Customer Service Agent

Enterprise-grade multi-agent AI customer service and automated ticket processing system.

---

## Features

- Multi-Agent Collaboration
- Long-Context Reasoning
- ERP Automation
- Intelligent Ticket Routing
- Emotion Analysis
- RAG Knowledge Base
- 7x24 AI Customer Support

---

## Tech Stack

- FastAPI
- Redis
- OpenAI API
- LangChain
- Docker

---

## Run

uvicorn app.main:app --reload
"""

with open("README.md", "w", encoding="utf-8") as f:
    f.write(readme.strip())

print("\nProject refactor completed successfully.")