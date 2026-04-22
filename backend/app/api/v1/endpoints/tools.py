from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import subprocess
import shlex
import urllib.parse
import re

router = APIRouter()

class ToolRequest(BaseModel):
    tool: str
    target: str

ALLOWED_TOOLS = {
    "curl": {"command": "curl -I -s --max-time 10", "desc": "Headers HTTP (Seguro)"},
    "nmap": {"command": "nmap -F -T4", "desc": "Scan Rápido de Portas"},
    "whois": {"command": "whois", "desc": "Consulta de Domínio"},
    "ping": {"command": "ping -c 4", "desc": "Teste de Conectividade (Ping)"}
}

def is_valid_target(target: str) -> bool:
    # Remove esquemas se presentes para alguns testes, mas permite URL válida ou IP
    if not target:
        return False
    # Previne injeção de comandos
    if re.search(r'[;&|`$<>\[\]{}\\()]', target):
        return False
    return True

@router.post("/run")
def run_manual_tool(req: ToolRequest):
    if req.tool not in ALLOWED_TOOLS:
        raise HTTPException(status_code=400, detail="Ferramenta não permitida.")
    
    if not is_valid_target(req.target):
        raise HTTPException(status_code=400, detail="Alvo inválido ou contém caracteres não permitidos.")
        
    base_cmd = ALLOWED_TOOLS[req.tool]["command"]
    
    # Montar comando seguro
    # shlex.split quebra o comando base em lista com segurança
    cmd_list = shlex.split(base_cmd)
    cmd_list.append(req.target)
    
    try:
        # Roda o comando com timeout de 30 segundos
        result = subprocess.run(
            cmd_list,
            capture_output=True,
            text=True,
            timeout=30
        )
        
        output = result.stdout
        if result.stderr:
            output += f"\n[Erros/Avisos]:\n{result.stderr}"
            
        if not output.strip():
            output = "[Sem saída retornada pelo comando]"
            
        return {"status": "success", "output": output}
    except subprocess.TimeoutExpired:
        return {"status": "error", "output": "Tempo limite excedido (30 segundos). O alvo pode estar demorando a responder."}
    except Exception as e:
        return {"status": "error", "output": f"Erro interno ao executar a ferramenta: {str(e)}"}
