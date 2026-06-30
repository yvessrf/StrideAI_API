from fastapi import FastAPI, Depends, HTTPException
from contextlib import asynccontextmanager
from src.database import init_db
from src.routers.workouts import router as workouts_router
from src.routers import auth

# 1. Definimos o gerenciador de ciclo de vida (Lifespan) correto
@asynccontextmanager
async def lifespan(app: FastAPI):
    # Tudo o que colocar ANTES do yield roda no STARTUP da API
    await init_db()
    print("Banco de dados inicializado com sucesso!")
    yield
    # Tudo o que colocar DEPOIS do yield roda no SHUTDOWN da API (quando ela desliga)
    print("Desligando a aplicação...")

# 2. Passamos o lifespan para a instância do FastAPI
app = FastAPI(title="StrideAI Backend", lifespan=lifespan)


# Regstra as rotas de treino e autenticação
app.include_router(auth.router)
app.include_router(workouts_router)



@app.get("/")
def read_root():
    return {"message": "StrideAI rodando com sucesso!"}