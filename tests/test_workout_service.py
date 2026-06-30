import pytest
from unittest.mock import MagicMock, AsyncMock
from src.schemas.workout import WorkoutCreate
from src.services.workout_service import WorkoutService

@pytest.mark.asyncio
async def test_registrar_treino_deve_calcular_pace_corretamente():  # <--- REMOVA O ARGUMENTO DAQUI
    # 1. ARRANGE
    mock_repository = MagicMock()
    mock_repository.create = AsyncMock(side_effect=lambda workout: workout)

    mock_ia_provider = MagicMock()
    mock_ia_provider.analisar_treino = AsyncMock(return_value="Análise simulada para testes unitários.")

    # Instancia o serviço localmente isolando do conftest
    service = WorkoutService(repository=mock_repository, ia_provider=mock_ia_provider)

    user_id = 1
    dados_entrada = WorkoutCreate(
        distancia_km=10.0,
        tempo_minutos=50.0,
        bpm_medio=150
    )

    # 2. ACT
    resultado = await service.registrar_treino(user_id=user_id, schema=dados_entrada)

    # 3. ASSERT
    assert resultado.id is None
    assert resultado.distancia_km == 10.0
    assert resultado.tempo_minutos == 50.0
    assert resultado.pace_medio == 5.0
    assert resultado.bpm_medio == 150
    assert resultado.analise_ia == "Análise simulada para testes unitários."
    assert resultado.user_id == user_id