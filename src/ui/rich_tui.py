from rich.live import Live
from rich.layout import Layout
from rich.panel import Panel
from rich.columns import Columns
from rich.table import Table
from rich.text import Text
from ..model.simulation import SIRSimulation
from src.ui.base import SimulationObserver

class RichTUIView(SimulationObserver):
    def __init__(self):
        self.live = Live(self._render(None), refresh_per_second=4, screen=True)
        self.live.start()

    def _render(self, sim: SIRSimulation):
        if sim is None:
            return Panel("Запуск симуляции...")

        # Подсчёт статистики
        s = len([a for a in sim.agents if a.state == "S"])
        i = len([a for a in sim.agents if a.state == "I"])
        r = len([a for a in sim.agents if a.state == "R"])

        # Карта мира
        grid = [["." for _ in range(sim.width)] for _ in range(sim.height)]
        for agent in sim.agents:
            char = {"S": "·", "I": "X", "R": "O"}[agent.state]
            color = {"S": "green", "I": "red", "R": "blue"}[agent.state]
            if 0 <= agent.y < sim.height and 0 <= agent.x < sim.width:
                grid[agent.y][agent.x] = f"[{color}]{char}[/{color}]"

        map_lines = "\n".join("".join(row) for row in grid)
        stats = f"Шаг: {sim.step_count} | 🟢 Здоровых: {s} | 🔴 Больных: {i} | 🔵 Выздоровело: {r}"

        layout = Layout(Panel(stats+'\n'+map_lines, style="bold yellow"))
        # layout["rest"].update(Layout(map_lines))
        # layout.split_column(
        #     Layout(Panel(stats, style="bold yellow")),
        #     Layout(map_lines)
        # )
        return layout

    def update(self, sim: SIRSimulation):
        self.live.update(self._render(sim))

    def stop(self):
        self.live.stop()