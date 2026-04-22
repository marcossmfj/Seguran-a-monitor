# SurfaceGuard AI - Plataforma SaaS de Inteligência Ofensiva 2.0

SurfaceGuard AI é uma plataforma de elite para monitoramento contínuo de superfície de ataque, detecção de segredos expostos e auditoria automatizada de segurança, agora reconstruída com estética "Cyber-Dark" e arquitetura stateless de alta performance.

## 🚀 Novas Funcionalidades (v2.0)

- **Estética Cyber-Dark:** Interface Next.js 14+ com Tailwind CSS, Shadcn/UI e Framer Motion para uma experiência visual premium.
- **Ownership Gate (Crítico):** Validação obrigatória de posse de domínio via registro DNS TXT ou arquivo HTML antes de qualquer scan ativo (Nuclei, Nmap).
- **Dork Builder Pro:** Motores de busca inteligentes categorizados por setor (Governo, Saúde, Financeiro).
- **Key Exposure Engine:** Detecção de segredos de alta precisão (AWS, Gemini, Stripe, Firebase) usando Regex avançado e Risk Scoring.
- **Dashboard "Visão Completa":** Acompanhamento em tempo real via polling, com Activity Feed e Security Score (A a F).
- **Relatórios Profissionais:** Geração de PDFs técnicos e executivos via WeasyPrint.

## 🛠️ Stack Tecnológica (Local Setup - No Docker)

- **Backend:** Python 3.11+, FastAPI, SQLAlchemy, Celery, Redis.
- **Frontend:** Next.js 14 (App Router), TypeScript, Tailwind CSS, Framer Motion, SWR.
- **Segurança (Necessário instalar no SO):** 
  - [Nmap](https://nmap.org/download.html)
  - [Nuclei](https://github.com/projectdiscovery/nuclei)
  - [Subfinder](https://github.com/projectdiscovery/subfinder)

## ⚙️ Guia de Instalação Local (Windows/Linux/Mac)

### 1. Pré-requisitos
- Python 3.11 ou superior instalado.
- Node.js 18 ou superior instalado.
- Redis Server rodando localmente (padrão porta 6379).

### 2. Configuração do Backend
Entre na pasta `backend`:
```bash
cd backend
python -m venv venv
source venv/bin/activate  # No Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Configuração do Frontend
Entre na pasta `frontend`:
```bash
cd frontend
npm install
```

## ⚡ Como Executar o Sistema

Para rodar o sistema completo localmente, você precisará de 4 terminais abertos:

1. **Terminal 1: Redis Server**
   ```bash
   redis-server
   ```

2. **Terminal 2: Backend API (FastAPI)**
   ```bash
   cd backend
   uvicorn app.main:app --reload
   ```

3. **Terminal 3: Celery Worker (Scans)**
   ```bash
   cd backend
   celery -A app.worker.celery_app worker --loglevel=info -Q scans -P solo
   ```

4. **Terminal 4: Frontend (Next.js)**
   ```bash
   cd frontend
   npm run dev
   ```

Acesse a plataforma em: [http://localhost:3000](http://localhost:3000)

## 🔒 Validação de Domínio (Ownership Gate)
Para realizar scans ativos em um domínio (ex: `alvo.com`), você deve provar a posse:
- **DNS:** Adicione um registro TXT no domínio `alvo.com` contendo `surfaceguard-verification=surfaceguard-dev-secret`.
- **HTML:** Crie o arquivo `http://alvo.com/surfaceguard.html` contendo o mesmo token.

---
Desenvolvido por **HK Security Systems**. Este software é destinado apenas para fins educacionais e de auditoria autorizada.
