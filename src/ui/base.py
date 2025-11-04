from abc import ABC, abstractmethod
class SimulationObserver(ABC):
    @abstractmethod
    def update(self):
        ...