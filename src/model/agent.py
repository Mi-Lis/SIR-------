from dataclasses import dataclass
import random

@dataclass
class IndividualAgent:
    id: int
    x: int
    y: int
    state: str  # "S", "I", "R"
    susceptibility: float    # 0.0–1.0
    infectiousness: float    # 0.0–1.0
    recovery_time: int       # сколько шагов болеть
    days_infected: int = 0

    def infect(self):
        if self.state == "S":
            self.state = "I"
            self.days_infected = 0

    def step(self):
        if self.state == "I":
            self.days_infected += 1
            if self.days_infected >= self.recovery_time:
                self.state = "R"