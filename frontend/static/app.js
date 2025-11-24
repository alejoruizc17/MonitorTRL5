// const API_BASE = "http://monitor.trl5:8000";

// =======================
// 1. Mostrar Servidores
// =======================
async function loadServers() {
    const res = await fetch(`${API_BASE}/servers`);
    const servers = await res.json();

    const container = document.getElementById("servers-section");
    container.innerHTML = "";

    servers.forEach(srv => {
        container.innerHTML += `
            <div class="col-md-4">
                <div class="card p-3 bg-secondary text-light">
                    <h5>${srv.hostname}</h5>
                    <p><strong>IP:</strong> ${srv.ip_address}</p>
                    <p><strong>Sistema:</strong> ${srv.system}</p>
                </div>
            </div>`;
    });
}

// =======================
// 2. Mostrar Alertas
// =======================
async function loadAlerts() {
    const res = await fetch(`${API_BASE}/alerts`);
    const alerts = await res.json();

    const table = document.querySelector("#alertTable tbody");
    table.innerHTML = "";

    alerts.forEach(a => {
        table.innerHTML += `
            <tr>
                <td>${a.host}</td>
                <td>${a.system}</td>
                <td>${a.alert_type}</td>
                <td>${a.message}</td>
                <td class="text-danger fw-bold">${a.level}</td>
                <td>${a.created_at}</td>
            </tr>`;
    });
}

// =======================
// 3. Gráficas CPU & RAM
// =======================
let cpuChart, ramChart;

async function loadCharts() {
    const res = await fetch(`${API_BASE}/metrics/latest?limit=20`);
    const data = await res.json();

    const cpuData = data.map(m => m.cpu ? parseInt(m.cpu.match(/\d+/)[0]) : 0);
    const ramData = data.map(m => {
        if (!m.memory) return 0;
        const nums = (m.memory.match(/\d+/g) || []);
        return nums.length >= 2 ? (100 - nums[0] * 100 / nums[1]) : 0;
    });

    const labels = data.map(d => d.host);

    if (cpuChart) cpuChart.destroy();
    if (ramChart) ramChart.destroy();

    cpuChart = new Chart(document.getElementById("cpuChart"), {
        type: "line",
        data: {
            labels,
            datasets: [{
                label: "CPU (%)",
                data: cpuData,
                borderColor: "red",
                tension: 0.3
            }]
        }
    });

    ramChart = new Chart(document.getElementById("ramChart"), {
        type: "line",
        data: {
            labels,
            datasets: [{
                label: "RAM (%)",
                data: ramData,
                borderColor: "yellow",
                tension: 0.3
            }]
        }
    });
}

// Cargar todo al iniciar
loadServers();
loadAlerts();
loadCharts();

// Recargar cada 10 segundos
setInterval(() => {
    loadServers();
    loadAlerts();
    loadCharts();
}, 10000);

