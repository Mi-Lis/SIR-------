from abc import ABC, abstractmethod
from typing import List, Set, Tuple
import random
from src.model.agent import IndividualAgent

class SimulationObserver(ABC):
    @abstractmethod
    def update(self, sim: "SIRSimulation"):
        pass

class SIRSimulation:
    def __init__(self, width: int, height: int):
        self.width = width
        self.height = height
        self.agents: List[IndividualAgent] = []
        self._observers: List[SimulationObserver] = []
        self.step_count = 0
        self.infection_prob = 0.3  # базовая вероятность

    def add_observer(self, obs: SimulationObserver):
        self._observers.append(obs)

    def notify(self):
        for obs in self._observers:
            obs.update(self)

    def add_agent(self, agent: IndividualAgent):
        self.agents.append(agent)

    def _get_neighbors(self, agent: IndividualAgent, radius: int = 1) -> List[IndividualAgent]:
        neighbors = []
        for other in self.agents:
            if other.id == agent.id:
                continue
            if abs(other.x - agent.x) <= radius and abs(other.y - agent.y) <= radius:
                neighbors.append(other)
        return neighbors

    def step(self):
        # 1. Обновляем состояние заражённых
        for agent in self.agents:
            agent.step()

        # 2. Распространение инфекции
        infected = [a for a in self.agents if a.state == "I"]
        for inf in infected:
            neighbors = self._get_neighbors(inf)
            for nb in neighbors:
                if nb.state != "S":
                    continue
                # Индивидуальная вероятность заражения
                prob = self.infection_prob * nb.susceptibility * inf.infectiousness
                if random.random() < prob:
                    nb.infect()

        self.step_count += 1
        self.notify()