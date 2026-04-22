import subprocess
import json
import logging
import os
from datetime import datetime, timedelta
from concurrent.futures import ThreadPoolExecutor
from app.worker import celery_app
from app.db.session import SessionLocal
from app.models.models import Scan, Finding, Alert
from app.services.dork_engine import dork_engine
from app.services.key_exposure import key_exposure_engine

logger = logging.getLogger(__name__)

def add_log(db, scan_id, message):
    scan = db.query(Scan).filter(Scan.id == scan_id).first()
    if scan:
        timestamp = datetime.now().strftime("%H:%M:%S")
        new_log = f"[{timestamp}] {message}\n"
        scan.logs = (scan.logs or "") + new_log
        db.commit()

def update_scan_status(db, scan_id, status, current_step=None, error=None):
    scan = db.query(Scan).filter(Scan.id == scan_id).first()
    if scan:
        scan.status = status
        if current_step:
            scan.current_step = current_step
        if error:
            scan.error_message = error
        if status == "completed":
            scan.completed_at = datetime.now()
            scan.current_step = "Operação Finalizada"
        db.commit()

def add_finding(db, scan_id, severity, title, description, poc=None, data=None):
    finding = Finding(scan_id=scan_id, severity=severity, title=title, description=description, poc=poc, data=data or {})
    db.add(finding)
    db.commit()

# --- MOTORES DE ATAQUE INDIVIDUAIS ---

def run_dorks(scan_id, target, sector, query):
    db = SessionLocal()
    try:
        add_log(db, scan_id, f"Iniciando Dork Builder para {target}...")
        # Rodar categorias em massa
        categories = ["credenciais", "admin", "iot", "configs"]
        for cat in categories:
            dorks = dork_engine.generate_dorks(target, cat)
            for d in dorks:
                add_finding(db, scan_id, d['severity'], d['title'], d['description'], d['poc'], d)
        add_log(db, scan_id, "Dork Builder finalizado.")
    finally: db.close()

def run_nmap(scan_id, target):
    db = SessionLocal()
    try:
        add_log(db, scan_id, f"Iniciando Nmap Agressivo em {target}...")
        result = subprocess.run(["nmap", "-sV", "-T4", "-F", target], capture_output=True, text=True, timeout=300)
        add_finding(db, scan_id, "low", "Nmap: Serviços Detectados", "Mapeamento de portas concluído", f"Nmap Output:\n{result.stdout[:200]}...", {"raw": result.stdout})
        
        # Scanner de chaves no output do Nmap
        keys = key_exposure_engine.scan_text(result.stdout)
        for k in keys:
            add_finding(db, scan_id, k['severity'], k['title'], k['description'], k['poc'], k['data'])
        
        add_log(db, scan_id, "Nmap finalizado.")
    except Exception as e:
        add_log(db, scan_id, f"Erro Nmap: {str(e)}")
    finally: db.close()

def run_nuclei(scan_id, target):
    db = SessionLocal()
    try:
        add_log(db, scan_id, f"Iniciando Nuclei Engine em {target}...")
        cmd = ["nuclei", "-u", f"http://{target}", "-silent", "-json"]
        res = subprocess.run(cmd, capture_output=True, text=True, timeout=600)
        for line in res.stdout.splitlines():
            try:
                f_data = json.loads(line)
                add_finding(db, scan_id, f_data.get("info", {}).get("severity", "medium"),
                            f_data.get("info", {}).get("name"), f_data.get("info", {}).get("description", "Vulnerabilidade detectada"), 
                            f"Nuclei Template: {f_data.get('template-id')}", f_data)
            except: continue
        add_log(db, scan_id, "Nuclei Engine finalizado.")
    except Exception as e:
        add_log(db, scan_id, f"Erro Nuclei: {str(e)}")
    finally: db.close()

# --- TASK PRINCIPAL COM PARALELISMO TOTAL ---

@celery_app.task(name="app.worker.tasks.run_custom_pentest", bind=True)
def run_custom_pentest(self, scan_id: int):
    db = SessionLocal()
    try:
        scan = db.query(Scan).filter(Scan.id == scan_id).first()
        if not scan: return
        
        target = scan.target
        sector = scan.sector or "geral"
        query = scan.custom_query
        tools = scan.selected_tools or []

        update_scan_status(db, scan_id, "running", current_step="Execução Paralela Iniciada")
        add_log(db, scan_id, "### SURFACEGUARD AI v2.0 - OFFENSIVE MODE ###")
        add_log(db, scan_id, f"Alvo: {target} | Paralelismo Ativado.")

        # Execução Paralela usando ThreadPoolExecutor para rodar os subprocessos simultaneamente
        with ThreadPoolExecutor(max_workers=5) as executor:
            futures = []
            if "dorks" in tools:
                futures.append(executor.submit(run_dorks, scan_id, target, sector, query))
            if "nmap" in tools:
                futures.append(executor.submit(run_nmap, scan_id, target))
            if "nuclei" in tools:
                futures.append(executor.submit(run_nuclei, scan_id, target))
            
            # Aguardar todas as ferramentas terminarem
            for future in futures:
                future.result()

        update_scan_status(db, scan_id, "completed")
        add_log(db, scan_id, "### SCAN CONCLUÍDO COM SUCESSO ###")
    except Exception as e:
        error_msg = f"Erro fatal: {str(e)}"
        update_scan_status(db, scan_id, "failed", error=error_msg)
        add_log(db, scan_id, f"CRITICAL ERROR: {error_msg}")
    finally:
        db.close()

@celery_app.task(name="app.worker.tasks.run_full_scan")
def run_full_scan(scan_id: int):
    db = SessionLocal()
    scan = db.query(Scan).filter(Scan.id == scan_id).first()
    if scan:
        scan.selected_tools = ["dorks", "nmap", "nuclei"]
        db.commit()
    db.close()
    run_custom_pentest.delay(scan_id)
