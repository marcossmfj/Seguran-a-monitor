from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Boolean, JSON, Text
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.db.session import Base

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    is_active = Column(Boolean, default=True)
    is_superuser = Column(Boolean, default=False)
    scans = relationship("Scan", back_populates="owner")

class Scan(Base):
    __tablename__ = "scans"
    id = Column(Integer, primary_key=True, index=True)
    target = Column(String, index=True, nullable=False)
    sector = Column(String, default="geral")
    type = Column(String, nullable=False) 
    status = Column(String, default="pending") 
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    completed_at = Column(DateTime(timezone=True), nullable=True)
    
    current_step = Column(String, default="Iniciando...")
    logs = Column(Text, default="") # NOVO: Console de logs em tempo real
    error_message = Column(Text, nullable=True)
    
    custom_query = Column(String, nullable=True) 
    selected_tools = Column(JSON, nullable=True) 
    
    is_scheduled = Column(Boolean, default=False)
    is_automated = Column(Boolean, default=False)
    frequency = Column(String, nullable=True)
    last_run = Column(DateTime(timezone=True), nullable=True)
    
    user_id = Column(Integer, ForeignKey("users.id"))
    owner = relationship("User", back_populates="scans")
    findings = relationship("Finding", back_populates="scan")
    alerts = relationship("Alert", back_populates="scan")

class Finding(Base):
    __tablename__ = "findings"
    id = Column(Integer, primary_key=True, index=True)
    scan_id = Column(Integer, ForeignKey("scans.id"))
    severity = Column(String, nullable=False)
    title = Column(String, nullable=False)
    description = Column(Text)
    poc = Column(Text, nullable=True) # NOVO: Prova de Conceito
    data = Column(JSON)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    scan = relationship("Scan", back_populates="findings")

class Alert(Base):
    __tablename__ = "alerts"
    id = Column(Integer, primary_key=True, index=True)
    scan_id = Column(Integer, ForeignKey("scans.id"))
    severity = Column(String, nullable=False)
    message = Column(Text, nullable=False)
    is_resolved = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    scan = relationship("Scan", back_populates="alerts")
