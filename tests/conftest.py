import pytest
from unittest.mock import MagicMock, AsyncMock
from src.services.workout_service import WorkoutService

@pytest.fixture
def mock_repository():
    repository = MagicMock()
    # Usando AsyncMock para o método de criar no banco
    repository.create = AsyncMock(side_effect=lambda workout: workout)
    return repository

@pytest.fixture
def mock_ia_provider():
    provider = MagicMock()
    # Usando AsyncMock para o método que chama a IA
    provider.analisar_treino = AsyncMock(return_value="Análise simulada para testes unitários.")
    return provider

@pytest.fixture
def workout_service(mock_repository, mock_ia_provider):
    return WorkoutService(repository=mock_repository, ia_provider=mock_ia_provider)