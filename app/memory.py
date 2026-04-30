import redis
import os

class Memory:
    def __init__(self):
        self.r = redis.Redis(
            host=os.getenv("REDIS_HOST", "localhost"),
            port=6379,
            decode_responses=True
        )

    def add(self, agent, content):
        self.r.rpush("memory", f"{agent}: {content}")

    def get(self):
        return "\n".join(self.r.lrange("memory", 0, -1))