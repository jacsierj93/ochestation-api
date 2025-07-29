from abc import ABC, abstractmethod

class IdGeneratorInterface(ABC):
    @abstractmethod
    def get_next_id(self) -> str:
        pass