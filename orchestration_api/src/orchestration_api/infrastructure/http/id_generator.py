from typing import Any, Dict
import requests

from orchestration_api.domain.services import IdGeneratorInterface

class IdGenerator(IdGeneratorInterface):

    MAX_RETRIES = 3

    def __init__(self, base_url: str = None):
        self.base_url = base_url
    
    def get_next_id(self) -> str:
        intents = 0

        while intents < self.MAX_RETRIES:
            current_value = self.get_current_id()
            new_value = current_value + 1
            next_value = self.test_and_set_numerator(current_value, new_value)
            if next_value is not None:
                return str(next_value)
        raise Exception(f"Failed to get next ID after multiple attempts: {e}")

    def get_current_id(self) -> str:
        response = requests.get(self.base_url)
        response.raise_for_status()
        print(response.json())
        return response.json().get("numerator")

    def test_and_set_numerator(self, old_value: int, new_value: int) -> int:
        response = requests.put(f"{self.base_url}/test-and-set", json={"oldValue": old_value, "newValue": new_value})
        if response.status_code == 200:
            return response.json().get("numerator")
        return None