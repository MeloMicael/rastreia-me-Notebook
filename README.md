# 🛰️ Sentinel

Software de rastreamento anti-furto para notebooks. Um agente leve roda no
dispositivo, coleta evidências de localização (IP público, redes Wi-Fi ao redor)
e reporta para um servidor próprio, com histórico consultável.

> ⚠️ **Uso ético** — Este projeto foi construído para rastrear **o próprio
> dispositivo do usuário**, com fins de recuperação em caso de furto e como
> projeto de aprendizado. Não deve ser instalado em dispositivos de terceiros
> sem consentimento.

---

## 🧭 Arquitetura

```
┌─────────────┐   HTTP POST    ┌─────────────┐
│   AGENTE    │ ─────────────> │  SERVIDOR   │
│ (notebook)  │   {dados}      │  (FastAPI)  │
│             │                │      │      │
│ coleta:     │ <───────────── │      ▼      │
│ - hostname  │   {status ok}  │  ┌────────┐ │
│ - IP        │                │  │ SQLite │ │
│ - Wi-Fi     │                │  └────────┘ │
└─────────────┘                └─────────────┘
```

- **Agente** — roda no notebook, coleta os dados e envia periodicamente.
- **Servidor** — recebe os check-ins, valida e grava no banco.
- **Banco** — armazena o histórico de localização.

---

## 🛠️ Stack

| Camada    | Tecnologia          |
|-----------|---------------------|
| Agente    | Python              |
| Backend   | FastAPI + Uvicorn   |
| Banco     | SQLite              |
| Rede      | Requests            |

---

## 🚀 Como rodar

### 1. Clonar e preparar o ambiente

```bash
git clone https://github.com/SEU_USUARIO/sentinel.git
cd sentinel

python -m venv venv
# Windows:
venv\Scripts\activate
# Linux/macOS:
source venv/bin/activate

pip install -r requirements.txt
```

### 2. Ligar o servidor

```bash
uvicorn servidor.servidor:app --reload
```

### 3. Disparar o agente (em outro terminal)

```bash
python agente/agente.py
```

### 4. Conferir os dados

- `http://127.0.0.1:8000/checkins` — histórico gravado
- `http://127.0.0.1:8000/docs` — interface de teste automática da API

---

## 🗺️ Roadmap

- [x] **Fase 1 — Prova de conceito**
  - [x] Agente coleta hostname, IP público e redes Wi-Fi
  - [x] Servidor recebe check-ins e grava em SQLite
  - [x] Listagem do histórico via API
- [ ] **Fase 2 — Backend + painel**
  - [ ] Autenticação (token/JWT)
  - [ ] Migração para PostgreSQL
  - [ ] Painel web em React com mapa (Leaflet)
- [ ] **Fase 3 — Agente resiliente**
  - [ ] Rodar como serviço no boot
  - [ ] Intervalo configurável + retry offline
- [ ] **Fase 4 — Modo "roubado"**
  - [ ] Geolocalização por Wi-Fi (Google Geolocation API)
  - [ ] Captura de webcam e tela sob demanda
- [ ] **Fase 5 — Robustez**
  - [ ] HTTPS obrigatório
  - [ ] Proteção de credenciais

---

## 📄 Licença

MIT — sinta-se livre para estudar e adaptar.
