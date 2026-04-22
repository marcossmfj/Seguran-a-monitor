import requests
import time
import sys

API_URL = "http://localhost:8000"
FRONTEND_URL = "http://localhost:3000"

def test_service(name, url):
    print(f"[?] Testando {name} ({url})...", end=" ", flush=True)
    try:
        response = requests.get(url, timeout=5)
        if response.status_code == 200:
            print("✅ OK")
            return True
        else:
            print(f"❌ ERRO (Status: {response.status_code})")
            return False
    except Exception as e:
        print(f"❌ FALHA (Não responde: {str(e)})")
        return False

def test_api_scan_creation():
    print("[?] Testando Criação de Scan via API...", end=" ", flush=True)
    try:
        payload = {"target": "google.com", "type": "dork"}
        response = requests.post(f"{API_URL}/api/v1/scans/", json=payload, timeout=5)
        if response.status_code == 200:
            scan_id = response.json().get("id")
            print(f"✅ OK (Scan ID: {scan_id})")
            return scan_id
        else:
            print(f"❌ ERRO ({response.text})")
            return None
    except Exception as e:
        print(f"❌ FALHA ({str(e)})")
        return None

def main():
    print("\n=== 🛡️ SURFACEGUARD SYSTEM CHECK ===\n")
    
    api_ok = test_service("Backend API", f"{API_URL}/health")
    front_ok = test_service("Frontend Dashboard", FRONTEND_URL)
    
    if api_ok:
        scan_id = test_api_scan_creation()
        if scan_id:
            print("[?] Aguardando processamento do Worker (5s)...")
            time.sleep(5)
            test_service("Resultado do Scan", f"{API_URL}/api/v1/scans/{scan_id}")
    
    print("\n=== FIM DO DIAGNÓSTICO ===\n")
    
    if not api_ok or not front_ok:
        sys.exit(1) # Reportar erro para a IA

if __name__ == "__main__":
    main()
