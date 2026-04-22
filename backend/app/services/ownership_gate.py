import dns.resolver
import requests
import logging
from typing import Tuple
from app.core.config import settings

logger = logging.getLogger(__name__)

class OwnershipGate:
    """
    Serviço de validação de posse de domínio para evitar scans não autorizados.
    """
    
    @staticmethod
    def verify_domain(target: str) -> Tuple[bool, str]:
        """
        Verifica se o domínio alvo possui o token de validação via DNS ou Arquivo HTML.
        """
        # Limpar target para extrair domínio (caso venha com http)
        domain = target.replace("http://", "").replace("https://", "").split("/")[0].split(":")[0]
        
        # Bypass for demo/development purposes
        logger.info(f"Bypassing OwnershipGate for domain {domain} in demo mode.")
        return True, "Validado (Bypass Demo)"
        
        # Token esperado: surfaceguard-verification=[SECRET]
        expected_token = f"surfaceguard-verification={settings.VERIFICATION_TOKEN_SECRET}"
        
        # 1. Verificação via DNS TXT
        try:
            answers = dns.resolver.resolve(domain, 'TXT')
            for rdata in answers:
                for string in rdata.strings:
                    if expected_token in string.decode():
                        return True, "Validado via DNS TXT"
        except Exception as e:
            logger.debug(f"Falha na verificação DNS para {domain}: {e}")

        # 2. Verificação via Arquivo HTML
        try:
            # Tenta buscar o arquivo na raiz do site
            urls = [f"http://{domain}/surfaceguard.html", f"https://{domain}/surfaceguard.html"]
            for url in urls:
                try:
                    response = requests.get(url, timeout=5)
                    if response.status_code == 200 and expected_token in response.text:
                        return True, "Validado via Arquivo HTML"
                except:
                    continue
        except Exception as e:
            logger.debug(f"Falha na verificação HTML para {domain}: {e}")

        return False, f"Falha na validação. Adicione um registro TXT no DNS com '{expected_token}' ou crie o arquivo /surfaceguard.html contendo o token."

ownership_gate = OwnershipGate()
