from pydantic import BaseModel
__version__ = "2025.11.04"

class SimulationConfig(BaseModel):
    width:int
    height:int
    output:int