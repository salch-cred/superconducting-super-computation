from fastapi import FastAPI
from pydantic import BaseModel
from src.model import JosephsonSpiker
app = FastAPI()
spiker = JosephsonSpiker()
class SpikerData(BaseModel):
    current: float
    critical_current: float
@app.post("/spike")
def spike(data: SpikerData):
    return {"spike": spiker.compute_phase(data.current, data.critical_current)}