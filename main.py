import random
from src.model.simulation import SIRSimulation
from src.model.agent import IndividualAgent
from src.ui.rich_tui import RichTUIView
from src.logger.csv_logger import CSVDataLogger
import time


from src.cli import parse_args
from src.config import SimulationConfig


def main():
    """
    Args:
        --width
        --height
    """
    args = parse_args()
    try:
        config = SimulationConfig(**args)
        print("✅ Конфигурация валидна:", config)
        # Запуск симуляции с config
    except Exception as e:
        print("❌ Ошибка в конфигурации:", e)
        exit(1)
    
    sim = SIRSimulation(width=config.width, height=config.height)
    view = RichTUIView()
    logger = CSVDataLogger()
    sim.add_observer(view)
    sim.add_observer(logger)
    # Создаём агентов
    for i in range(config.height*config.width):

        agent = IndividualAgent(
                id=i,
                x=i%config.width,
                y = i // config.width,
                state="S",
                susceptibility=random.uniform(0.4, 1.0),      # разная у всех
                infectiousness=random.uniform(0.3, 0.9),       # разная у заражённых
                recovery_time=random.randint(8, 20)            # разное время выздоровления
            )
        sim.add_agent(agent)

    # Заражаем одного случайного
    patient_zero = random.choice(sim.agents)
    patient_zero.infect()
    patient_zero.infectiousness = 0.95  # супер-заразный

    try:
        while True:
            sim.step()
            time.sleep(0.1)
            # Остановка, если эпидемия закончилась
            if all(a.state != "I" for a in sim.agents):
                break
    finally:
        view.stop()
    
    if config.output:
        logger.save()

if __name__ == "__main__":
    main()