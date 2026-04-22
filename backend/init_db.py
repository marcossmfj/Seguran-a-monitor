import logging
import sys
import os

# Adiciona o diretório atual ao PYTHONPATH para importar o app
sys.path.append(os.getcwd())

from app.db.session import engine, Base
from app.models import models
from sqlalchemy import text

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def init():
    try:
        logger.info("Limpando banco de dados (DROP TABLES)...")
        Base.metadata.drop_all(bind=engine)
        
        logger.info("Criando tabelas no banco de dados...")
        Base.metadata.create_all(bind=engine)
        
        # Verificar se as tabelas foram criadas
        with engine.connect() as conn:
            result = conn.execute(text("SELECT tablename FROM pg_catalog.pg_tables WHERE schemaname = 'public'"))
            tables = [row[0] for row in result]
            logger.info(f"Tabelas encontradas: {tables}")
            
        logger.info("Banco de dados inicializado com sucesso!")
    except Exception as e:
        logger.error(f"Erro ao inicializar banco de dados: {e}")
        sys.exit(1)

if __name__ == "__main__":
    init()
