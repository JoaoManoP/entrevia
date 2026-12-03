"""Entrevia: operação de serviços com uma base SQLite compartilhada."""
import argparse
import getpass
import hashlib
import hmac
import os
import secrets
import sqlite3
from contextlib import contextmanager
from pathlib import Path
from typing import Literal

from fastapi import Depends, FastAPI, Header, HTTPException
from fastapi.responses import FileResponse
from fastapi.security import HTTPBasic, HTTPBasicCredentials
from pydantic import BaseModel, Field

ROOT = Path(__file__).resolve().parent
DB = Path(os.environ.get("ENTREVIA_DB", Path.home() / ".entrevia" / "operacao.db"))
app = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)
basic = HTTPBasic()
SCHEMA = """
CREATE TABLE IF NOT EXISTS users (
 login TEXT PRIMARY KEY, team TEXT NOT NULL, salt BLOB NOT NULL, digest BLOB NOT NULL
);
CREATE TABLE IF NOT EXISTS orders (
 id INTEGER PRIMARY KEY, team TEXT NOT NULL, client TEXT NOT NULL, title TEXT NOT NULL,
 owner TEXT NOT NULL REFERENCES users(login), status TEXT NOT NULL, next_step TEXT NOT NULL,
 version INTEGER NOT NULL DEFAULT 1, request_id TEXT NOT NULL, UNIQUE(team,request_id)
);
CREATE TABLE IF NOT EXISTS events (
 id INTEGER PRIMARY KEY, order_id INTEGER NOT NULL REFERENCES orders(id),
 actor TEXT NOT NULL, status TEXT NOT NULL, owner TEXT NOT NULL, next_step TEXT NOT NULL,
 at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
"""

@contextmanager
def database():
    connection = sqlite3.connect(DB, timeout=10)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys=ON")
    try:
        with connection:
            yield connection
    finally:
        connection.close()

def initialize():
    DB.parent.mkdir(parents=True, exist_ok=True)
    with database() as db:
        db.executescript(SCHEMA)

def digest(password, salt):
    return hashlib.scrypt(password.encode(), salt=salt, n=2**15, r=8, p=1, maxmem=64*1024**2)

def user(credentials: HTTPBasicCredentials = Depends(basic)):
    with database() as db:
        row = db.execute("SELECT * FROM users WHERE login=?", (credentials.username,)).fetchone()
    computed = digest(credentials.password, row["salt"] if row else bytes(16))
    if not row or not hmac.compare_digest(computed, row["digest"]):
        raise HTTPException(401, "Credenciais inválidas", headers={"WWW-Authenticate": "Basic"})
    return dict(row)

def mutation(x_entrevia: str = Header()):
    if x_entrevia != "operacao":
        raise HTTPException(403)

class Progress(BaseModel):
    owner: str = Field(min_length=1, max_length=80)
    status: Literal["Aberta", "Em execução", "Aguardando", "Concluída"]
    next_step: str = Field(min_length=1, max_length=600)

class NewOrder(Progress):
    client: str = Field(min_length=1, max_length=120)
    title: str = Field(min_length=1, max_length=160)
    request_id: str = Field(min_length=16, max_length=80)

class Change(Progress):
    version: int = Field(ge=1)

def validate(db, team, data):
    if any(not s.strip() for s in (data.next_step, getattr(data,"client","-"), getattr(data,"title","-"))):
        raise HTTPException(422, "Preencha os campos obrigatórios")
    if not db.execute("SELECT 1 FROM users WHERE team=? AND login=?", (team,data.owner)).fetchone():
        raise HTTPException(422, "Escolha uma pessoa da equipe")

def record(db, order_id, actor, data):
    db.execute("INSERT INTO events(order_id,actor,status,owner,next_step) VALUES(?,?,?,?,?)",
               (order_id, actor, data.status, data.owner, data.next_step))

@app.get("/")
def home(member=Depends(user)):
    return FileResponse(ROOT / "painel.html", headers={"Cache-Control":"no-store"})

@app.get("/api/fila")
def queue(member=Depends(user)):
    team = member["team"]
    with database() as db:
        return {"team":team, "login":member["login"],
                "owners":[r[0] for r in db.execute("SELECT login FROM users WHERE team=? ORDER BY login",(team,))],
                "orders":[dict(r) for r in db.execute("SELECT id,client,title,owner,status,next_step,version FROM orders WHERE team=? ORDER BY id DESC",(team,))]}

@app.post("/api/ordens", dependencies=[Depends(mutation)])
def create(data: NewOrder, member=Depends(user)):
    with database() as db:
        db.execute("BEGIN IMMEDIATE")
        validate(db, member["team"], data)
        old = db.execute("SELECT id FROM orders WHERE team=? AND request_id=?", (member["team"], data.request_id)).fetchone()
        if old:
            return {"id":old["id"]}
        cursor = db.execute("INSERT INTO orders(team,client,title,owner,status,next_step,request_id) VALUES(?,?,?,?,?,?,?)",
                            (member["team"],data.client,data.title,data.owner,data.status,data.next_step,data.request_id))
        record(db,cursor.lastrowid,member["login"],data)
        return {"id":cursor.lastrowid}

@app.put("/api/ordens/{order_id}", dependencies=[Depends(mutation)])
def update(order_id:int, data:Change, member=Depends(user)):
    with database() as db:
        db.execute("BEGIN IMMEDIATE")
        validate(db,member["team"],data)
        current = db.execute("SELECT version FROM orders WHERE team=? AND id=?", (member["team"],order_id)).fetchone()
        if not current:
            raise HTTPException(404)
        if current["version"] != data.version:
            raise HTTPException(409,"A ordem mudou. Feche e abra novamente para revisar.")
        db.execute("UPDATE orders SET owner=?,status=?,next_step=?,version=version+1 WHERE id=?",
                   (data.owner,data.status,data.next_step,order_id))
        record(db,order_id,member["login"],data)
        return {"id":order_id}

@app.get("/api/ordens/{order_id}/historico")
def history(order_id:int, member=Depends(user)):
    with database() as db:
        if not db.execute("SELECT 1 FROM orders WHERE team=? AND id=?", (member["team"],order_id)).fetchone():
            raise HTTPException(404)
        return [dict(r) for r in db.execute("SELECT at,actor,owner,status,next_step FROM events WHERE order_id=? ORDER BY id DESC",(order_id,))]

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("login")
    parser.add_argument("equipe")
    args = parser.parse_args()
    password = getpass.getpass("Senha (mínimo de 12 caracteres): ")
    if len(password)<12 or password != getpass.getpass("Repita a senha: "):
        parser.error("Confira o tamanho e a confirmação da senha.")
    initialize()
    salt = secrets.token_bytes(16)
    with database() as db:
        try:
            db.execute("INSERT INTO users VALUES(?,?,?,?)",(args.login,args.equipe,salt,digest(password,salt)))
        except sqlite3.IntegrityError:
            parser.error("Login já cadastrado.")
