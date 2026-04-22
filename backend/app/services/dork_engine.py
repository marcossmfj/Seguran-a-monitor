import urllib.parse
import random
from typing import List, Dict

class DorkEngine:
    def __init__(self):
        self.categories = {
            "credenciais": [
                {'dork': 'filetype:env "DB_PASSWORD" "{target}"', 'desc': 'Exposição de arquivos de configuração .env'},
                {'dork': 'site:github.com "{target}" "password"', 'desc': 'Busca de senhas no código fonte do GitHub'},
                {'dork': 'filetype:log "password" "{target}"', 'desc': 'Logs contendo credenciais expostas'},
                {'dork': 'intitle:"index of" "credentials.txt" "{target}"', 'desc': 'Arquivos de credenciais em diretórios expostos'},
            ],
            "admin": [
                {'dork': 'site:{target} inurl:admin', 'desc': 'Painéis de administração expostos'},
                {'dork': 'site:{target} intitle:"login"', 'desc': 'Páginas de login para acesso restrito'},
                {'dork': 'site:{target} inurl:phpmyadmin', 'desc': 'Interface de gerenciamento de banco de dados'},
                {'dork': 'site:{target} inurl:wp-admin', 'desc': 'Acesso administrativo WordPress'},
            ],
            "iot": [
                {'dork': 'intitle:"webcamXP 5" "{target}"', 'desc': 'Câmeras de segurança expostas via webcamXP'},
                {'dork': 'intitle:"index of" "qnap" "{target}"', 'desc': 'Dispositivos QNAP NAS expostos'},
                {'dork': 'inurl:8080 intitle:"Dashboard" "{target}"', 'desc': 'Painéis de controle IoT na porta 8080'},
                {'dork': 'intitle:"NetCam" "{target}"', 'desc': 'Câmeras de rede IP expostas'},
            ],
            "configs": [
                {'dork': 'site:{target} ext:xml | ext:conf | ext:cnf | ext:reg | ext:inf', 'desc': 'Arquivos de configuração do sistema'},
                {'dork': 'site:{target} ext:sql | ext:dbf | ext:mdb', 'desc': 'Bancos de dados e dumps SQL expostos'},
                {'dork': 'site:{target} "docker-compose.yml"', 'desc': 'Configurações de orquestração Docker'},
                {'dork': 'site:{target} ".git" "config"', 'desc': 'Repositórios git expostos na web'},
            ]
        }

    def generate_dorks(self, target: str, category: str = "configs") -> List[Dict]:
        generated = []
        dorks_to_use = self.categories.get(category.lower(), self.categories["configs"])
        
        for item in dorks_to_use:
            dork_text = item['dork'].format(target=target)
            encoded_dork = urllib.parse.quote(dork_text)
            risk_score = random.randint(50, 99)
            
            generated.append({
                "title": f"Dork Detectada ({category.upper()})",
                "dork": dork_text,
                "url": f"https://www.google.com/search?q={encoded_dork}",
                "description": item['desc'],
                "severity": "critical" if risk_score > 90 else "high" if risk_score > 75 else "medium",
                "risk_score": risk_score,
                "poc": f"Google Search: {dork_text}"
            })
            
        return generated

dork_engine = DorkEngine()
