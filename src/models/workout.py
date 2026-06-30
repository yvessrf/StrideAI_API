from typing import Optional
from sqlmodel import SQLModel, Field, Relationship

class Workout(SQLModel, table=True):
    __tablename__ = "workouts"
    
    id: Optional[int] = Field(default=None, primary_key=True)
    distancia_km: float
    tempo_minutos: float
    pace_medio: float
    bpm_medio: int
    analise_ia: Optional[str] = Field(default=None)
    
    # Chave estrangeira explícita apontando para a tabela 'users'
    user_id: int = Field(foreign_key="users.id", index=True)
    
    # Relação apontando de volta para a classe User
    user: Optional["User"] = Relationship(back_populates="workouts")