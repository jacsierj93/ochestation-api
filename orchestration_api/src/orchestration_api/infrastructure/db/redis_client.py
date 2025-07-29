from redis import Redis
from typing import Optional

class RedisClient:
    def __init__(self, host: str = 'localhost', port: int = 6379, db: int = 0):
        self.redis = Redis(host=host, port=port, db=db)

    def set_idempotency_key(self, key: str, value: str) -> None:
        self.redis.set(key, value)

    def get_idempotency_key(self, key: str) -> Optional[str]:
        return self.redis.get(key)

    def delete_idempotency_key(self, key: str) -> None:
        self.redis.delete(key)