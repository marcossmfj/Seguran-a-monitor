from fastapi import APIRouter, Depends, HTTPException, Response, BackgroundTasks
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.models.models import Scan, Finding, Alert
from app.worker.tasks import run_custom_pentest
from app.services.report_generator import report_generator
from app.services.ownership_gate import ownership_gate
from pydantic import BaseModel
from typing import List, Optional

router = APIRouter()

class ScanCreate(BaseModel):
    target: str
    type: str
    sector: Optional[str] = "geral"
    custom_query: Optional[str] = None
    selected_tools: Optional[List[str]] = ["dorks", "nmap", "nuclei"]
    is_scheduled: Optional[bool] = False
    frequency: Optional[str] = None

@router.post("/")
def create_scan(scan_in: ScanCreate, background_tasks: BackgroundTasks, db: Session = Depends(get_db)):
    # 1. Ownership Gate: Se houver ferramentas ativas, exige validação de posse
    active_tools = ["nmap", "nuclei", "nikto"]
    if any(tool in (scan_in.selected_tools or []) for tool in active_tools):
        is_verified, msg = ownership_gate.verify_domain(scan_in.target)
        if not is_verified:
            raise HTTPException(status_code=403, detail=msg)

    new_scan = Scan(
        target=scan_in.target,
        sector=scan_in.sector,
        type=scan_in.type,
        status="pending",
        user_id=1, 
        custom_query=scan_in.custom_query,
        selected_tools=scan_in.selected_tools,
        is_scheduled=scan_in.is_scheduled,
        frequency=scan_in.frequency,
        current_step="Iniciando processos..."
    )
    db.add(new_scan)
    db.commit()
    db.refresh(new_scan)
    
    if not scan_in.is_scheduled:
        if scan_in.type == "full":
            run_custom_pentest.delay(new_scan.id)
        else:
            run_custom_pentest.delay(new_scan.id)
            
    return new_scan

@router.get("/")
def list_scans(db: Session = Depends(get_db)):
    return db.query(Scan).order_by(Scan.created_at.desc()).all()

@router.get("/alerts")
def list_alerts(db: Session = Depends(get_db)):
    return db.query(Alert).order_by(Alert.created_at.desc()).all()

@router.delete("/{scan_id}")
def delete_scan(scan_id: int, db: Session = Depends(get_db)):
    scan = db.query(Scan).filter(Scan.id == scan_id).first()
    if not scan: raise HTTPException(status_code=404, detail="Scan not found")
    db.query(Finding).filter(Finding.scan_id == scan_id).delete()
    db.query(Alert).filter(Alert.scan_id == scan_id).delete()
    db.delete(scan)
    db.commit()
    return {"message": "Scan deleted"}

@router.post("/{scan_id}/stop")
def stop_scan(scan_id: int, db: Session = Depends(get_db)):
    scan = db.query(Scan).filter(Scan.id == scan_id).first()
    if not scan: raise HTTPException(status_code=404, detail="Scan not found")
    scan.status = "failed"
    scan.current_step = "Interrompido pelo usuário"
    db.commit()
    return {"message": "Scan stopped"}

@router.get("/{scan_id}")
def get_scan(scan_id: int, db: Session = Depends(get_db)):
    scan = db.query(Scan).filter(Scan.id == scan_id).first()
    if not scan: raise HTTPException(status_code=404, detail="Scan not found")
    findings = db.query(Finding).filter(Finding.scan_id == scan_id).all()
    return {"scan": scan, "findings": findings}

@router.get("/{scan_id}/report")
def download_report(scan_id: int, db: Session = Depends(get_db)):
    scan = db.query(Scan).filter(Scan.id == scan_id).first()
    findings = db.query(Finding).filter(Finding.scan_id == scan_id).all()
    report_content = report_generator.generate_pdf(scan, findings)
    
    # Detectar se é o fallback de texto (começa com '=' ou não é PDF válido)
    is_text = report_content.startswith(b"\n====") or report_content.startswith(b"====")
    
    if is_text:
        return Response(
            content=report_content, 
            media_type="text/plain", 
            headers={"Content-Disposition": f"attachment; filename=Report_{scan.target}.txt"}
        )
    
    return Response(
        content=report_content, 
        media_type="application/pdf", 
        headers={"Content-Disposition": f"attachment; filename=Report_{scan.target}.pdf"}
    )
