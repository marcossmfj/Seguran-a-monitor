import re
from typing import List, Dict

class KeyExposureEngine:
    def __init__(self):
        # Padrões de alta precisão para detecção de segredos modernos
        self.patterns = {
            "AWS Access Key": {
                "regex": r"\b(AKIA|ASCA|AGPA|AIDA|AROA|AIPA|ANPA|ANVA|APKA)[A-Z0-9]{16}\b",
                "risk_score": 90,
                "severity": "critical"
            },
            "AWS Secret Access Key": {
                "regex": r"\b[A-Za-z0-9/+=]{40}\b",
                "risk_score": 95,
                "severity": "critical"
            },
            "Google API Key": {
                "regex": r"AIza[0-9A-Za-z-_]{35}",
                "risk_score": 85,
                "severity": "critical"
            },
            "OpenAI API Key": {
                "regex": r"sk-[a-zA-Z0-9]{48}",
                "risk_score": 98,
                "severity": "critical"
            },
            "Gemini API Key": {
                "regex": r"AIzaSy[a-zA-Z0-9_-]{33}",
                "risk_score": 95,
                "severity": "critical"
            },
            "GitHub Personal Access Token": {
                "regex": r"ghp_[a-zA-Z0-9]{36}",
                "risk_score": 80,
                "severity": "high"
            },
            "Stripe Secret Key": {
                "regex": r"sk_live_[0-9a-zA-Z]{24}",
                "risk_score": 98,
                "severity": "critical"
            },
            "Azure Connection String": {
                "regex": r"DefaultEndpointsProtocol=https;AccountName=[a-zA-Z0-9]+;AccountKey=[a-zA-Z0-9+/=]{88}",
                "risk_score": 95,
                "severity": "critical"
            }
        }

    def scan_text(self, text: str) -> List[Dict]:
        findings = []
        for name, info in self.patterns.items():
            matches = re.finditer(info["regex"], text)
            for match in matches:
                findings.append({
                    "title": f"Chave Exposta: {name}",
                    "description": f"Foi detectado um padrão compatível com {name} exposto.",
                    "match": match.group(),
                    "severity": info["severity"],
                    "risk_score": info["risk_score"],
                    "poc": f"Detecção via Regex: {match.group()[:5]}...{match.group()[-5:]}",
                    "data": {
                        "key_type": name,
                        "match_preview": f"{match.group()[:6]}...{match.group()[-4:]}"
                    }
                })
        return findings

key_exposure_engine = KeyExposureEngine()
