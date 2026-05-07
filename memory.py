import redis
import json

class RedisMemory:

    def __init__(self):
        self.client = redis.Redis(
            host="localhost",
            port=6379,
            decode_responses=True
        )

    def save_message(self, user_id, role, content):

        key = f"chat:{user_id}"

        history = self.client.get(key)

        if history:
            history = json.loads(history)
        else:
            history = []

        history.append({
            "role": role,
            "content": content
        })

        self.client.set(
            key,
            json.dumps(history[-20:])
        )

    def get_history(self, user_id):

        key = f"chat:{user_id}"

        history = self.client.get(key)

        if history:
            return json.loads(history)

        return []