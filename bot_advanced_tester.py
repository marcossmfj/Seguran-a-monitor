import requests
import time
import sys
import os

API_URL = "http://localhost:8000"
FRONTEND_URL = "http://localhost:3000"
DB_URL = "postgresql://postgres:postgres@localhost:5432/surfaceguard"

def test_service(name, url):
    print(f"[?] Testando {name} ({url})...", end=" ", flush=True)
    try:
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            print("✅ OK")
            return True
        else:
            print(f"❌ ERRO (Status: {response.status_code})")
            return False
    except Exception as e:
        print(f"❌ FALHA (Não responde: {str(e)})")
        return False

def test_cors():
    print("[?] Testando CORS Policy...", end=" ", flush=True)
    try:
        headers = {
            "Origin": "http://localhost:3000",
            "Access-Control-Request-Method": "POST",
            "Access-Control-Request-Headers": "Content-Type",
        }
        response = requests.options(f"{API_URL}/api/v1/scans/", headers=headers, timeout=5)
        if "Access-Control-Allow-Origin" in response.headers:
            print("✅ OK")
            return True
        else:
            print("❌ FALHA (Header CORS ausente)")
            return False
    except Exception as e:
        print(f"❌ FALHA ({str(e)})")
        return False

def test_full_flow():
    print("[?] Testando Fluxo de Scan Completo...", end=" ", flush=True)
    try:
        # 1. Criar Scan
        payload = {"target": "duvudazero.com.br", "type": "manual", "selected_tools": ["dorks"]}
        response = requests.post(f"{API_URL}/api/v1/scans/", json=payload, timeout=5)
        if response.status_code != 200:
            print(f"❌ FALHA ao criar scan ({response.text})")
            return False
        
        scan_id = response.json().get("id")
        
        # 2. Verificar se aparece na listagem
        response = requests.get(f"{API_URL}/api/v1/scans/", timeout=5)
        if not any(s['id'] == scan_id for s in response.json()):
            print("❌ FALHA (Scan não aparece na listagem)")
            return False
        
        # 3. Testar Geração de Relatório
        print(f"\n[?] Aguardando Worker e testando Relatório (ID {scan_id})...", end=" ", flush=True)
        time.sleep(2)
        response = requests.get(f"{API_URL}/api/v1/scans/{scan_id}/report", timeout=10)
        if response.status_code == 200:
            content_type = response.headers.get("Content-Type", "")
            size = len(response.content)
            if size > 100:
                print(f"✅ OK ({content_type}, {size} bytes)")
                return True
            else:
                print(f"❌ FALHA (Relatório vazio/pequeno: {size} bytes)")
                return False
        else:
            print(f"❌ FALHA no relatório (Status: {response.status_code})")
            return False
            
    except Exception as e:
        print(f"❌ FALHA NO FLUXO ({str(e)})")
        return False

def main():
    print("\n" + "="*50)
    print("🛡️  SURFACEGUARD AI v2.0 - ADVANCED HEALTH CHECK")
    print("="*50 + "\n")
    
    # Check infrastructure first
    infra_ok = True
    if not test_service("Backend API", f"{API_URL}/health"): infra_ok = False
    if not test_service("Frontend Dashboard", FRONTEND_URL): infra_ok = False
    
    if infra_ok:
        test_cors()
        test_full_flow()
    else:
        print("\n⚠️  INFRAESTRUTURA INDISPONÍVEL. Tente reiniciar os .bat.")
        print("Certifique-se que o uvicorn iniciou na porta 8000.")

    print("\n" + "="*50)
    print("FIM DO DIAGNÓSTICO")
    print("="*50 + "\n")

if __name__ == "__main__":
    main()
