# src/schemas/workout.py
from pydantic import BaseModel, computed_field
from typing import Optional
from datetime import datetime

# Garanta que o nome seja exatamente WorkoutCreate
class WorkoutCreate(BaseModel):
    distancia_km: float
    tempo_minutos: float
    pace_medio: float
    bpm_medio: int

class WorkoutResponse(BaseModel):
    id: int
    distancia_km: float
    tempo_minutos: float
    pace_medio: float
    bpm_medio: int
    analise_ia: Optional[str] = None
    user_id: int
    
    @computed_field
    @property
    def pace_formatado(self) -> str:
        """Transforma 5.5 em '5:30 min/km'"""
        try:
            minutos = int(self.tempo_minutos // self.distancia_km)
            segundos = int(round(((self.tempo_minutos / self.distancia_km) - minutos) * 60))
            if segundos == 60:
                minutos += 1
                segundos = 0
            return f"{minutos}:{segundos:02d} min/km"
        except ZeroDivisionError:
            return "0:00 min/km"

    class Config:
        from_attributes = True

class WorkoutStatsResponse(BaseModel):
    total_treinos: int
    total_distancia_km: float
    total_tempo_minutos: float
    pace_medio_geral: str
    bpm_medio_geral: float