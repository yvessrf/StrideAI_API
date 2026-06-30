from src.models.workout import Workout
from src.schemas.workout import WorkoutCreate
from src.repositories.workout_repository import WorkoutRepository
from src.services.ia_service import gerar_analise_treino
from sqlmodel import select, func
from src.schemas.workout import WorkoutStatsResponse

class WorkoutService:
    # Removemos o ia_provider do construtor, mantendo apenas o repositório
    def __init__(self, repository: WorkoutRepository):
        self.repository = repository

    async def registrar_treino(self, user_id: int, schema: WorkoutCreate) -> Workout:
        # Lógica de Negócio: Calcular o Pace Médio (Minutos por Quilômetro)
        pace = schema.tempo_minutos / schema.distancia_km
        pace_arredondado = round(pace, 2)
        
        # Busca a análise gerada chamando diretamente a nossa função do Gemini
        analise = await gerar_analise_treino(
            distancia=schema.distancia_km,
            tempo=schema.tempo_minutos,
            pace=pace_arredondado,
            bpm=schema.bpm_medio
        )
        
        # Cria a instância do Model do banco (e o user_id já vem real via JWT!)
        novo_treino = Workout(
            distancia_km=schema.distancia_km,
            tempo_minutos=schema.tempo_minutos,
            pace_medio=pace_arredondado,
            bpm_medio=schema.bpm_medio,
            analise_ia=analise,
            user_id=user_id
        )
        
        # Salva usando o repositório
        return await self.repository.create(novo_treino)


    async def obter_estatisticas(self, user_id: int) -> WorkoutStatsResponse:
        # Query que executa funções de agregação direto no banco de dados
        query = select(
            func.count(Workout.id).label("total_treinos"),
            func.sum(Workout.distancia_km).label("total_distancia"),
            func.sum(Workout.tempo_minutos).label("total_tempo"),
            func.avg(Workout.bpm_medio).label("bpm_medio")
        ).where(Workout.user_id == user_id)
        
        result = await self.repository.session.exec(query)
        stats = result.first()
        
        # Se o atleta não tiver treinos, devolvemos tudo zerado de forma segura
        if not stats or stats.total_treinos == 0:
            return WorkoutStatsResponse(
                total_treinos=0,
                total_distancia_km=0.0,
                total_tempo_minutos=0.0,
                pace_medio_geral="0:00 min/km",
                bpm_medio_geral=0.0
            )
            
        # Calcular o pace médio geral baseado nos totais acumulados
        total_minutos = stats.total_tempo
        total_km = stats.total_distancia
        
        minutos_pace = int(total_minutos // total_km)
        segundos_pace = int(round(((total_minutos / total_km) - minutos_pace) * 60))
        if segundos_pace == 60:
            minutos_pace += 1
            segundos_pace = 0
        pace_formatado = f"{minutos_pace}:{segundos_pace:02d} min/km"
        
        return WorkoutStatsResponse(
            total_treinos=stats.total_treinos,
            total_distancia_km=round(stats.total_distancia, 2),
            total_tempo_minutos=round(stats.total_tempo, 2),
            pace_medio_geral=pace_formatado,
            bpm_medio_geral=round(stats.bpm_medio, 1)
        )