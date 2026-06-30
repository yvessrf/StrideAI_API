from fastapi import APIRouter, Depends, status
from sqlmodel import select
from sqlmodel.ext.asyncio.session import AsyncSession
from src.database import get_session
from src.models import Workout, User
from src.schemas.workout import WorkoutCreate, WorkoutResponse
from src.repositories.workout_repository import WorkoutRepository
from src.services.workout_service import WorkoutService
from src.core.security import get_current_user
from typing import List
from src.schemas.workout import WorkoutStatsResponse

# Protege todas as rotas com o JWT
router = APIRouter(prefix="/workouts", tags=["Workouts"], dependencies=[Depends(get_current_user)])

@router.post("/", response_model=WorkoutResponse, status_code=status.HTTP_201_CREATED)
async def criar_treino(
    schema: WorkoutCreate,
    session: AsyncSession = Depends(get_session),
    current_user: User = Depends(get_current_user)
):
    # 1. Instancia o repositório e injeta no serviço
    repository = WorkoutRepository(session)
    service = WorkoutService(repository=repository)
    
    # 2. Delega TODA a lógica (cálculo de pace, chamada ao Gemini e persistência) para o Service
    return await service.registrar_treino(user_id=current_user.id, schema=schema)

@router.get("/stats", response_model=WorkoutStatsResponse)
async def obter_estatisticas_treinos(
    session: AsyncSession = Depends(get_session),
    current_user: User = Depends(get_current_user)
):
    repository = WorkoutRepository(session)
    service = WorkoutService(repository=repository)
    
    return await service.obter_estatisticas(user_id=current_user.id)


@router.get("/", response_model=List[WorkoutResponse])
async def listar_meus_treinos(
    session: AsyncSession = Depends(get_session),
    current_user: User = Depends(get_current_user)
):
    # Busca os treinos do usuário logado, ordenando do mais recente para o mais antigo (ID decrescente)
    result = await session.exec(
        select(Workout)
        .where(Workout.user_id == current_user.id)
        .order_by(Workout.id.desc())
    )
    return result.all()