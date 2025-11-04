import csv
from src.model.simulation import SIRSimulation
# TODO: доделать логгер
# TODO: добавить визуализацию
# TODO: добавить тесты
# TODO: добавить запуск через консоль

class CSVDataLogger:
    def __init__(self):
        self.csv_template = ("step", "health", "ill", "outill")
        self.data = []
        pass
    def update(self, sim: SIRSimulation):
        health = sum([1 for _ in sim.agents if _.state=="S"])
        ill = sum([1 for _ in sim.agents if _.state=="I"])
        outill = sum([1 for _ in sim.agents if _.state=="R"])
        new_step = [sim.step_count, health, ill, outill]
        self.data.append(new_step)
    
    def save(self):
        
        with open("output/data.csv", "w", newline='') as file:
            writer = csv.DictWriter(file, self.csv_template)

            writer.writeheader()
            for line in self.data:
                writer.writerow({k:v for k, v in zip(self.csv_template, line)})