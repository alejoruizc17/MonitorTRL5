# 🚀 MonitorTRL5  
**Plataforma de Monitorización de Servidores Linux y Windows sin Agentes (TRL5)**  
Proyecto de Grado – UNAD  
Desarrollado por: Alejandro Ruiz,  Carlos Babativa  

---

# 📘 Descripción del Proyecto

**MonitorTRL5** es un prototipo funcional (Nivel de Madurez Tecnológica **TRL5**) diseñado para la monitorización de servidores **Linux y Windows** mediante técnicas *agentless* (sin agentes).

El sistema está compuesto por:

- 🟦 **Backend (FastAPI + Python + Docker)**  
  - Recolección de métricas vía SSH (Linux) y WinRM (Windows)  
  - Almacenamiento en SQLite  
  - Scheduler automático cada 2 minutos  
  - Sistema de alertas inteligentes (CPU, RAM, Disco)  
  - API REST documentada con Swagger/OpenAPI

- 🟩 **Frontend (HTML + Bootstrap + Chart.js + Docker)**  
  - Dashboard en tiempo real  
  - Visualización de métricas  
  - Tablas de servidores y alertas  
  - Gráficas de CPU y RAM  

- 🟧 **docker-compose** para orquestar backend + frontend.

El objetivo principal es demostrar la **viabilidad técnica** del modelo de monitoreo sin agentes bajo un entorno relevante, cumpliendo los requisitos del nivel **TRL5**.

---

# 🎯 Características Principales

### ✔ Monitorización sin agentes
- Linux vía SSH usando Python Paramiko  
- Windows vía WinRM usando pywinrm

### ✔ Scheduler integrado (APScheduler)
Ejecuta recolecciones automáticas cada 2 minutos.

### ✔ Base de datos SQLite
Almacena:
- Métricas históricas
- Alertas generadas
- Servidores registrados
- Credenciales asociadas

### ✔ Sistema de alertas
Genera alertas críticas cuando:
- CPU > umbral
- RAM > umbral
- Disco libre < umbral

### ✔ API REST
Endpoints como:
/collect/linux
/collect/windows
/servers
/credentials
/alerts
/metrics/latest




### ✔ Dashboard completo
- Servidores registrados  
- Alertas recientes  
- Gráficas dinámicas  
- Actualización automática cada 10 segundos  

---

# 🏗 Arquitectura del Proyecto

MonitorTRL5/
│
├── backend/
│ ├── collectors/
│ ├── scheduler/
│ ├── database/
│ ├── main.py
│ ├── Dockerfile
│ └── requirements.txt
│
├─ frontend/
  ├── static/
  │ ├── index.html
  │ ├── styles.css
  │ └── app.js
  └── Dockerfile

Requisitos:
- Docker

🧪 Nivel de Madurez Tecnológica (TRL5)

Este prototipo cumple con los requerimientos del nivel TRL5, incluyendo:

✔ Prototipo funcional completo
✔ Validación técnica del concepto
✔ Pruebas en entorno real (WSL, Linux, Windows, Docker)
✔ Recolección real de métricas
✔ Alertas automáticas
✔ Dashboard operativo

Este nivel permite demostrar la viabilidad técnica de la futura plataforma de monitoreo.

👨💻 Tecnologías Usadas
Backend
-Python 3.10
-FastAPI
-APScheduler
-SQLAlchemy
-Paramiko
-PyWinRM
-SQLite
-Docker

Frontend
-HTML / CSS
-Bootstrap 5
-Chart.js
-JavaScript (Fetch API)
-Nginx / Docker

DevOps
-Docker

📌 Cómo Contribuir

Pull Requests y recomendaciones son bienvenidos.

📄 Licencia

MIT License
Libre para uso académico y profesional.


✨ Autor

Alejandro Ruiz C. - Carlos Babativa
Proyecto de Grado – Ingeniería de Sistemas
Universidad Nacional Abierta y a Distancia (UNAD)

