from redis import Redis
from uuid import uuid4
from typing import Optional
from fastapi import Depends
from dependency_injector.wiring import inject, Provide
from orchestration_api.di import Container

class IdempotencyKeyManager:
    def __init__(self, redis_client: Redis):
        self.redis_client = redis_client

    def generate_key(self) -> str:
        return str(uuid4())

    def store_key(self, key: str, value: Optional[str] = None) -> None:
        self.redis_client.set(key, value)

    def check_key(self, key: str) -> Optional[str]:
        return self.redis_client.get(key)

    def delete_key(self, key: str) -> None:
        self.redis_client.delete(key)

@inject
def get_idempotency_key_manager(
    redis_client: Redis = Depends(Provide[Container.redis_client])
) -> IdempotencyKeyManager:
    return IdempotencyKeyManager(redis_client)