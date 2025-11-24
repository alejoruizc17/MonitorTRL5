from sqlalchemy import create_engine, Column, Integer, String, Text, DateTime
from sqlalchemy.orm import declarative_base, sessionmaker
from datetime import datetime

# Crear motor SQLite (archivo local)
engine = create_engine("sqlite:///metrics.db", echo=False)

# Base de datos ORM
Base = declarative_base()

# Definir la tabla de métricas

class Metric(Base):
    __tablename__ = "metrics"

    id = Column(Integer, primary_key=True, index=True)
    host = Column(String(100))
    system = Column(String(20))   # "linux" o "windows"
    cpu = Column(Text)
    memory = Column(Text)
    disk = Column(Text)
    uptime = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)

class Credential(Base):
    __tablename__ = "credentials"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(100))
    password = Column(String(200))
    type = Column(String(20))  # linux / windows
    description = Column(String(255))
    created_at = Column(DateTime, default=datetime.utcnow)

class Server(Base):
    __tablename__ = "servers"

    id = Column(Integer, primary_key=True, index=True)
    hostname = Column(String(100))
    ip_address = Column(String(100))
    system = Column(String(20))  # linux / windows
    cred_id = Column(Integer)    # FK: Credential.id
    created_at = Column(DateTime, default=datetime.utcnow)

class Alert(Base):
    __tablename__ = "alerts"

    id = Column(Integer, primary_key=True, index=True)
    host = Column(String(100))
    system = Column(String(20))
    alert_type = Column(String(50))
    message = Column(Text)
    level = Column(String(10))   # info / warning / critical
    created_at = Column(DateTime, default=datetime.utcnow)

# Crear la tabla si no existe
Base.metadata.create_all(engine)

# Crear sesión para insertar/consultar
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)

def save_metric(data):
    session = SessionLocal()

    metrics = data.get("metrics", {})

    record = Metric(
        host=data.get("host", "unknown"),
        system=data.get("system", "unknown"),
        cpu=metrics.get("cpu_raw") or metrics.get("cpu"),
        memory=metrics.get("memory_raw") or metrics.get("ram"),
        disk=metrics.get("disk_raw") or metrics.get("disk"),
        uptime=metrics.get("uptime") or metrics.get("uptime_raw")
    )

    session.add(record)
    session.commit()

    saved_id = record.id

    session.close()

    return {"status": "saved", "id": saved_id}

def create_credential(username, password, type, description=""):
    session = SessionLocal()
    cred = Credential(
        username=username,
        password=password,
        type=type,
        description=description
    )
    session.add(cred)
    session.commit()
    saved_id = cred.id
    session.close()
    return {"status": "saved", "cred_id": saved_id}

def create_server(hostname, ip_address, system, cred_id):
    session = SessionLocal()
    server = Server(
        hostname=hostname,
        ip_address=ip_address,
        system=system,
        cred_id=cred_id
    )
    session.add(server)
    session.commit()
    saved_id = server.id
    session.close()
    return {"status": "saved", "server_id": saved_id}

def save_alert(host, system, alert_type, message, level="warning"):
    session = SessionLocal()
    alert = Alert(
        host=host,
        system=system,
        alert_type=alert_type,
        message=message,
        level=level
    )
    session.add(alert)
    session.commit()
    session.close()
