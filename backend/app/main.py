from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.v1.api import api_router
from app.db.session import engine, Base
from app.models import models
import time
import logging

# Configurar logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Criar tabelas com lógica de retry (Módulo 6: Resiliência)
def init_db():
    max_retries = 15
    retry_count = 0
    while retry_count < max_retries:
        try:
            # Tentar criar tabelas
            Base.metadata.create_all(bind=engine)
            logger.info("Banco de dados sincronizado com sucesso!")
            return True
        except Exception as e:
            retry_count += 1
            logger.warning(f"Tentativa {retry_count}/{max_retries}: Banco de dados não pronto ({str(e)}). Aguardando...")
            time.sleep(5)
    
    logger.error("Falha crítica ao conectar ao banco de dados após várias tentativas.")
    return False

# Inicializar DB antes de subir o app
init_db()

# Seed inicial (User ID: 1)
from app.db.session import SessionLocal
from app.models.models import User
try:
    db = SessionLocal()
    if not db.query(User).filter(User.id == 1).first():
        admin = User(
            id=1,
            email="admin@surfaceguard.ai",
            hashed_password="hashed_placeholder_password",
            is_active=True,
            is_superuser=True
        )
        db.add(admin)
        db.commit()
    db.close()
except Exception as e:
    logger.error(f"Erro ao criar usuário admin inicial: {e}")

app = FastAPI(
    title="SurfaceGuard AI API",
    description="API para o SaaS de Segurança Ofensiva SurfaceGuard AI",
    version="0.1.0"
)

# Configurar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://127.0.0.1:3000",
        "*"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(api_router, prefix="/api/v1")

@app.get("/")
def read_root():
    return {"status": "SurfaceGuard AI API is running"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}
