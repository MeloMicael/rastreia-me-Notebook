"""
SERVIDOR - Fase 1 do rastreador
--------------------------------
Recebe os "check-ins" enviados pelo agente (que roda no notebook)
e grava tudo num banco SQLite. Também expoe uma rota pra voce
listar o historico.

Como rodar:
    uvicorn servidor:app --reload

Depois acesse:
    http://127.0.0.1:8000/checkins   -> ve os dados gravados
    http://127.0.0.1:8000/docs       -> interface de teste automatica
"""

"só pra commitar"

from fastapi import FastAPI          # framework web
from pydantic import BaseModel       # valida o formato dos dados que chegam
from datetime import datetime        # pra carimbar a hora de cada check-in
import sqlite3                       # banco de dados que ja vem no Python


# ---------------------------------------------------------------------------
# 1) O "molde" dos dados que o agente vai enviar.
#    Se algo chegar fora desse formato, o FastAPI ja responde erro sozinho.
# ---------------------------------------------------------------------------
class CheckIn(BaseModel):
    hostname: str            # nome do notebook, ex: "DESKTOP-CAIO"
    ip_publico: str          # o IP como a internet enxerga o notebook
    redes_wifi: list[str]    # lista de nomes das redes Wi-Fi ao redor


# ---------------------------------------------------------------------------
# 2) Cria a tabela no banco (roda uma vez quando o servidor sobe).
#    IF NOT EXISTS = nao da erro se a tabela ja existir.
# ---------------------------------------------------------------------------
def init_db():
    conn = sqlite3.connect("rastreamento.db")   # abre (ou cria) o arquivo
    conn.execute("""
        CREATE TABLE IF NOT EXISTS checkins (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            hostname TEXT,
            ip_publico TEXT,
            redes_wifi TEXT,
            criado_em TEXT
        )
    """)
    conn.commit()   # salva de verdade
    conn.close()    # fecha a conexao


init_db()

app = FastAPI()


# ---------------------------------------------------------------------------
# 3) Endpoint que RECEBE um check-in do agente.
#    Os "?" no INSERT (query parametrizada) protegem contra SQL injection.
# ---------------------------------------------------------------------------
@app.post("/checkin")
def receber_checkin(dados: CheckIn):
    conn = sqlite3.connect("rastreamento.db")
    conn.execute(
        "INSERT INTO checkins (hostname, ip_publico, redes_wifi, criado_em) "
        "VALUES (?, ?, ?, ?)",
        (
            dados.hostname,
            dados.ip_publico,
            ",".join(dados.redes_wifi),      # lista -> texto "Casa,Vizinho"
            datetime.now().isoformat(),      # data/hora atual
        ),
    )
    conn.commit()
    conn.close()
    return {"status": "ok", "recebido_em": datetime.now().isoformat()}


# ---------------------------------------------------------------------------
# 4) Endpoint que LISTA todos os check-ins (mais recentes primeiro).
# ---------------------------------------------------------------------------
@app.get("/checkins")
def listar_checkins():
    conn = sqlite3.connect("rastreamento.db")
    conn.row_factory = sqlite3.Row   # faz cada linha virar algo tipo dicionario
    linhas = conn.execute(
        "SELECT * FROM checkins ORDER BY id DESC"
    ).fetchall()
    conn.close()
    return [dict(linha) for linha in linhas]