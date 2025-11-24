from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from collectors.linux import get_linux_metrics
from collectors.windows import get_windows_metrics
from database.db import save_metric
from database.db import SessionLocal, Metric
from database.db import create_credential, create_server, Credential, Server
from scheduler.task import start_scheduler
from database.db import SessionLocal, Alert

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],        # Permitir cualquier origen (ideal para TRL5)
    allow_credentials=True,
    allow_methods=["*"],        # Permitir todos los métodos: GET, POST, etc.
    allow_headers=["*"],        # Permitir cualquier encabezado
)


class ServerCredentials(BaseModel):
    host: str
    user: str
    password: str

class CredentialIn(BaseModel):
    username: str
    password: str
    type: str
    description: str | None = ""

class ServerIn(BaseModel):
    hostname: str
    ip_address: str
    system: str
    cred_id: int

@app.get("/")
def root():
    return {"status": "ok", "message": "Backend TRL5 funcionando 🎉"}

@app.on_event("startup")
async def startup_event():
    start_scheduler()

@app.post("/collect/linux")
def collect_linux(creds: ServerCredentials):
    result = get_linux_metrics(creds.host, creds.user, creds.password)
    if result["status"] == "success":
        save_metric(result)
    return result

@app.post("/collect/windows")
def collect_windows(creds: ServerCredentials):
    result = get_windows_metrics(creds.host, creds.user, creds.password)
    if result["status"] == "success":
        save_metric(result)
    return result

@app.get("/metrics/latest")
def latest_metrics(limit: int = 10):
    session = SessionLocal()
    data = session.query(Metric).order_by(Metric.id.desc()).limit(limit).all()
    session.close()
    return data

@app.post("/credentials")
def add_credential(data: CredentialIn):
    result = create_credential(
        username=data.username,
        password=data.password,
        type=data.type,
        description=data.description
    )
    return result

@app.post("/servers")
def add_server(data: ServerIn):
    result = create_server(
        hostname=data.hostname,
        ip_address=data.ip_address,
        system=data.system,
        cred_id=data.cred_id
    )
    return result

@app.get("/credentials")
def list_credentials():
    session = SessionLocal()
    data = session.query(Credential).all()
    session.close()
    return data

@app.get("/servers")
def list_servers():
    session = SessionLocal()
    data = session.query(Server).all()
    session.close()
    return data


@app.get("/alerts")
def list_alerts(limit: int = 50):
    session = SessionLocal()
    data = session.query(Alert).order_by(Alert.id.desc()).limit(limit).all()
    session.close()
    return data


@app.get("/alerts/{host}")
def alerts_by_host(host: str, limit: int = 50):
    session = SessionLocal()
    data = (
        session.query(Alert)
        .filter(Alert.host == host)
        .order_by(Alert.id.desc())
        .limit(limit)
        .all()
    )
    session.close()
    return data

