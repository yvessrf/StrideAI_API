from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError, jwt
from datetime import datetime, timedelta, timezone
from typing import Optional
import jwt
from passlib.context import CryptContext
from sqlmodel import select
from sqlmodel.ext.asyncio.session import AsyncSession
from src.database import get_session  # Ajuste o import conforme seu projeto
from src.models.user import User

# Indica ao FastAPI que o token deve vir no header Authorization
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/token")

# Configuração do algoritmo de Hash para as senhas
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# Configurações do JWT (Em produção, estas variáveis vêm do arquivo .env)
SECRET_KEY = "sua_chave_secreta_super_segura_desenvolvimento"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

async def get_current_user(
    token: str = Depends(oauth2_scheme),
    session: AsyncSession = Depends(get_session)
) -> User:
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Não foi possível validar as credenciais.",
        headers={"WWW-Authenticate": "Bearer"},
    )
    
    try:
        # Decodifica o token JWT
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        email: str = payload.get("sub")
        if email is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception
        
    # Busca o usuário no banco de dados usando o e-mail do token
    result = await session.exec(select(User).where(User.email == email))
    user = result.first()
    
    if user is None:
        raise credentials_exception
        
    return user

def verificar_senha(senha_penta: str, senha_hash: str) -> bool:
    """Compara a senha digitada com o hash salvo no banco."""
    return pwd_context.verify(senha_penta, senha_hash)

def gerar_hash_senha(senha: str) -> str:
    """Gera um hash seguro a partir da senha em texto limpo."""
    return pwd_context.hash(senha)

def criar_token_acesso(dados: dict, expires_delta: Optional[timedelta] = None) -> str:
    """Gera um token JWT assinado com tempo de expiração."""
    dados_para_criptografar = dados.copy()
    
    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
        
    dados_para_criptografar.update({"exp": expire})
    token_jwt = jwt.encode(dados_para_criptografar, SECRET_KEY, algorithm=ALGORITHM)
    return token_jwt