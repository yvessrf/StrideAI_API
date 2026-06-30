import os
from sqlalchemy.ext.asyncio import create_async_engine
from sqlalchemy.orm import sessionmaker
from sqlmodel import SQLModel
from sqlmodel.ext.asyncio.session import AsyncSession
from src.models import User, Workout

DATABASE_URL = os.getenv(
    "DATABASE_URL", 
    "postgresql+asyncpg://postgres:secret_password@localhost:5432/strideai_dev"
)

engine = create_async_engine(DATABASE_URL, echo=True)

# Função auxiliar (Injeção de Dependência do FastAPI) para abrir e fechar a conexão por requisição
async def get_session() -> AsyncSession:
    async_session = sessionmaker(
        engine, class_=AsyncSession, expire_on_commit=False
    )
    async with async_session() as session:
        yield session

# Função para criar as tabelas ao iniciar a aplicação (em produção usaríamos Alembic)
async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(SQLModel.metadata.create_all)