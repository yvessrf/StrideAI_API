from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlmodel import select
from src.database import get_session
from src.models.user import User
from src.schemas.user import UserCreate, UserResponse, Token
from src.core.security import gerar_hash_senha, verificar_senha, criar_token_acesso

router = APIRouter(prefix="/auth", tags=["Autenticação"])

@router.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def registrar_usuario(schema: UserCreate, session=Depends(get_session)):
    # Verifica se o e-mail já está cadastrado
    result = await session.exec(select(User).where(User.email == schema.email))
    usuario_existente = result.one_or_none()
    
    if usuario_existente:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Este e-mail já está cadastrado."
        )
    
    # Cria o novo usuário aplicando o hash na senha
    novo_usuario = User(
        nome=schema.nome,
        email=schema.email,
        senha_hash=gerar_hash_senha(schema.senha)
    )
    
    session.add(novo_usuario)
    await session.commit()
    await session.refresh(novo_usuario)
    return novo_usuario

@router.post("/token", response_model=Token)
async def login(form_data: OAuth2PasswordRequestForm = Depends(), session=Depends(get_session)):
    # O OAuth2PasswordRequestForm usa o campo 'username' para o e-mail por padrão
    result = await session.exec(select(User).where(User.email == form_data.username))
    usuario = result.one_or_none()
    
    if not usuario or not verificar_senha(form_data.password, usuario.senha_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="E-mail ou senha incorretos.",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # Gera o token JWT guardando o e-mail do usuário no "sub" (subject)
    access_token = criar_token_acesso(dados={"sub": usuario.email})
    return {"access_token": access_token, "token_type": "bearer"}