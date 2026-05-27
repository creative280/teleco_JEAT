const DashboardApp = {
  charts: {},
  activeTab: "contratos",
  months: ["Ene", "Feb", "Mar", "Abr", "May", "Jun", "Jul", "Ago", "Sep", "Oct", "Nov", "Dic"],

  async init() {
    try {
      const [kpis, facturacion, planes, pagos, ultimos] = await Promise.all([
        this.get("/api/dashboard/kpis"),
        this.get("/api/dashboard/facturacion-mensual"),
        this.get("/api/dashboard/contratos-por-plan"),
        this.get("/api/dashboard/pagos-por-metodo"),
        this.get("/api/dashboard/ultimos"),
      ]);

      this.renderKPIs(kpis);
      this.renderMonthlyChart(facturacion);
      this.renderPlans(planes);
      this.renderPaymentsChart(pagos);
      this.renderTabs();
      this.renderTable(ultimos);
    } catch (error) {
      document.getElementById("kpiRow").innerHTML = `
        <div class="col-12">
          <div class="alert alert-danger">No fue posible cargar el dashboard. Verifique que FastAPI este activo en ${window.API_BASE_URL}.</div>
        </div>`;
      console.error(error);
    }
  },

  async get(path) {
    const response = await fetch(`${window.API_BASE_URL}${path}`);
    if (!response.ok) throw new Error(`Error ${response.status} en ${path}`);
    return response.json();
  },

  formatCurrency(value) {
    return Number(value || 0).toLocaleString("es-CO", {
      style: "currency",
      currency: "COP",
      maximumFractionDigits: 0,
    });
  },

  renderKPIs(kpis) {
    const cards = [
      { label: "Clientes registrados", value: kpis.total_clientes, color: "blue", footer: "Base comercial activa" },
      { label: "Contratos activos", value: kpis.contratos_activos, color: "purple", footer: "Servicios en operacion" },
      { label: "Facturacion del mes", value: this.formatCurrency(kpis.facturacion_mes), color: "teal", footer: "Ingresos emitidos" },
      { label: "Tickets abiertos", value: kpis.tickets_abiertos, color: "pink", footer: "Soporte pendiente" },
    ];

    document.getElementById("kpiRow").innerHTML = cards
      .map((kpi) => `
        <div class="col-sm-6 col-xl-3">
          <div class="kpi-card ${kpi.color}">
            <div class="kpi-value">${kpi.value}</div>
            <div class="kpi-label">${kpi.label}</div>
            <div class="kpi-footer">${kpi.footer}</div>
          </div>
        </div>`)
      .join("");
  },

  renderMonthlyChart(rows) {
    const labels = rows.map((row) => this.months[row.mes - 1]);
    const values = rows.map((row) => row.total);
    const ctx = document.getElementById("monthlyChart");

    this.charts.monthly = new Chart(ctx, {
      type: "bar",
      data: {
        labels,
        datasets: [{
          label: "Facturacion",
          data: values,
          backgroundColor: "rgba(74, 144, 226, 0.85)",
          borderRadius: 4,
        }],
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        plugins: {
          legend: { display: false },
          tooltip: { callbacks: { label: (ctx) => this.formatCurrency(ctx.raw) } },
        },
        scales: {
          x: { grid: { display: false } },
          y: { beginAtZero: true, ticks: { callback: (value) => this.formatCurrency(value) } },
        },
      },
    });
  },

  renderPlans(plans) {
    const max = Math.max(...plans.map((plan) => plan.cantidad), 1);
    document.getElementById("plansList").innerHTML = plans
      .map((plan) => `
        <div class="product-row">
          <div class="product-name" title="${plan.plan}">${plan.plan}</div>
          <div class="product-bar-wrap">
            <div class="product-bar" style="width: ${(plan.cantidad / max) * 100}%"></div>
          </div>
          <div class="product-meta">
            <div class="product-value">${plan.cantidad}</div>
          </div>
        </div>`)
      .join("");
  },

  renderPaymentsChart(rows) {
    const ctx = document.getElementById("paymentsChart");
    this.charts.payments = new Chart(ctx, {
      type: "doughnut",
      data: {
        labels: rows.map((row) => row.metodo),
        datasets: [{
          data: rows.map((row) => row.total),
          backgroundColor: ["#4a90e2", "#48c9b0", "#ba68c8", "#f06292", "#ffc107", "#20c997"],
        }],
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        plugins: {
          tooltip: { callbacks: { label: (ctx) => `${ctx.label}: ${this.formatCurrency(ctx.raw)}` } },
        },
      },
    });
  },

  renderTabs() {
    const tabs = [
      { id: "contratos", label: "Ultimos contratos" },
      { id: "facturas", label: "Ultimas facturas" },
      { id: "tickets", label: "Ultimos tickets" },
    ];
    document.getElementById("tableTabs").innerHTML = tabs
      .map((tab) => `<button class="table-tab ${tab.id === this.activeTab ? "active" : ""}" data-tab="${tab.id}">${tab.label}</button>`)
      .join("");
  },

  renderTable(data) {
    const renderers = {
      contratos: {
        columns: ["ID", "Cliente", "Plan", "Estado", "Fecha"],
        rows: data.contratos.map((row) => [row.id, row.cliente, row.plan, row.estado, row.fecha]),
      },
      facturas: {
        columns: ["ID", "Valor", "Estado", "Fecha"],
        rows: data.facturas.map((row) => [row.id, this.formatCurrency(row.valor), row.estado, row.fecha]),
      },
      tickets: {
        columns: ["ID", "Cliente", "Asunto", "Estado", "Fecha"],
        rows: data.tickets.map((row) => [row.id, row.cliente, row.asunto, row.estado, row.fecha.slice(0, 10)]),
      },
    };

    const update = () => {
      const table = renderers[this.activeTab];
      document.getElementById("tableHead").innerHTML = `<tr>${table.columns.map((col) => `<th>${col}</th>`).join("")}</tr>`;
      document.getElementById("tableBody").innerHTML = table.rows
        .map((row) => `<tr>${row.map((cell) => `<td>${cell}</td>`).join("")}</tr>`)
        .join("");
    };

    document.querySelectorAll(".table-tab").forEach((button) => {
      button.addEventListener("click", () => {
        this.activeTab = button.dataset.tab;
        document.querySelectorAll(".table-tab").forEach((tab) => tab.classList.remove("active"));
        button.classList.add("active");
        update();
      });
    });

    update();
  },
};

document.addEventListener("DOMContentLoaded", () => DashboardApp.init());
