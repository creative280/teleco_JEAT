const CrudApp = {
  data: [],
  modal: null,

  init() {
    this.modal = new bootstrap.Modal(document.getElementById("entityModal"));
    this.renderForm();
    this.bindEvents();
    this.loadData();
  },

  endpoint() {
    return `${window.API_BASE_URL}/api/${window.ENTITY_CONFIG.endpoint}/`;
  },

  bindEvents() {
    document.getElementById("reloadBtn").addEventListener("click", () => this.loadData());
    document.getElementById("newRecordBtn").addEventListener("click", () => this.openCreate());
    document.getElementById("entityForm").addEventListener("submit", (event) => this.save(event));
  },

  async request(url, options = {}) {
    const response = await fetch(url, {
      headers: { "Content-Type": "application/json", ...(options.headers || {}) },
      ...options,
    });
    if (!response.ok) {
      const error = await response.json().catch(() => ({ detail: "Error inesperado" }));
      throw new Error(error.detail || "No se pudo completar la operacion.");
    }
    if (response.status === 204) return null;
    return response.json();
  },

  async loadData() {
    try {
      this.data = await this.request(this.endpoint());
      this.renderTable();
    } catch (error) {
      this.showAlert(error.message, "danger");
    }
  },

  renderTable() {
    const { columns, idField } = window.ENTITY_CONFIG;
    document.getElementById("crudHead").innerHTML = `
      <tr>
        ${columns.map((column) => `<th>${this.label(column)}</th>`).join("")}
        <th>Acciones</th>
      </tr>`;

    document.getElementById("crudBody").innerHTML = this.data
      .map((row) => `
        <tr>
          ${columns.map((column) => `<td>${this.formatValue(row[column])}</td>`).join("")}
          <td class="text-nowrap">
            <button class="btn btn-outline-primary btn-sm" onclick="CrudApp.openEdit(${row[idField]})"><i class="bi bi-pencil"></i></button>
            <button class="btn btn-outline-danger btn-sm" onclick="CrudApp.deleteRecord(${row[idField]})"><i class="bi bi-trash"></i></button>
          </td>
        </tr>`)
      .join("");
  },

  renderForm() {
    document.getElementById("formFields").innerHTML = window.ENTITY_CONFIG.fields
      .map((field) => {
        const required = field.required ? "required" : "";
        const common = `class="form-control" id="${field.name}" name="${field.name}" ${required}`;
        if (field.type === "textarea") {
          return `<div class="col-md-12"><label class="form-label">${field.label}</label><textarea ${common} rows="3"></textarea></div>`;
        }
        if (field.type === "select") {
          return `
            <div class="col-md-6">
              <label class="form-label">${field.label}</label>
              <select ${common}>
                <option value="">Seleccione...</option>
                ${(field.options || []).map((option) => `<option value="${option}">${option}</option>`).join("")}
              </select>
            </div>`;
        }
        if (field.type === "checkbox") {
          return `
            <div class="col-md-6 d-flex align-items-end">
              <div class="form-check mb-2">
                <input class="form-check-input" type="checkbox" id="${field.name}" name="${field.name}">
                <label class="form-check-label" for="${field.name}">${field.label}</label>
              </div>
            </div>`;
        }
        return `<div class="col-md-6"><label class="form-label">${field.label}</label><input type="${field.type}" ${common}></div>`;
      })
      .join("");
  },

  openCreate() {
    document.getElementById("modalTitle").textContent = `Nuevo registro - ${window.ENTITY_CONFIG.title}`;
    document.getElementById("recordId").value = "";
    document.getElementById("entityForm").reset();
    window.ENTITY_CONFIG.fields.forEach((field) => {
      if (field.type === "checkbox") document.getElementById(field.name).checked = true;
    });
  },

  openEdit(id) {
    const row = this.data.find((item) => item[window.ENTITY_CONFIG.idField] === id);
    if (!row) return;
    document.getElementById("modalTitle").textContent = `Editar registro - ${window.ENTITY_CONFIG.title}`;
    document.getElementById("recordId").value = id;
    window.ENTITY_CONFIG.fields.forEach((field) => {
      const element = document.getElementById(field.name);
      const value = row[field.name];
      if (field.type === "checkbox") {
        element.checked = Boolean(value);
      } else if (field.type === "datetime-local" && value) {
        element.value = value.slice(0, 16);
      } else {
        element.value = value ?? "";
      }
    });
    this.modal.show();
  },

  getPayload() {
    const payload = {};
    window.ENTITY_CONFIG.fields.forEach((field) => {
      const element = document.getElementById(field.name);
      if (field.type === "checkbox") {
        payload[field.name] = element.checked;
        return;
      }
      if (element.value === "") return;
      payload[field.name] = field.type === "number" ? Number(element.value) : element.value;
    });
    return payload;
  },

  async save(event) {
    event.preventDefault();
    const id = document.getElementById("recordId").value;
    const method = id ? "PUT" : "POST";
    const url = id ? `${this.endpoint()}${id}` : this.endpoint();

    try {
      await this.request(url, { method, body: JSON.stringify(this.getPayload()) });
      this.modal.hide();
      this.showAlert("Registro guardado correctamente.", "success");
      await this.loadData();
    } catch (error) {
      this.showAlert(error.message, "danger");
    }
  },

  async deleteRecord(id) {
    if (!confirm("Confirma que desea eliminar este registro?")) return;
    try {
      await this.request(`${this.endpoint()}${id}`, { method: "DELETE" });
      this.showAlert("Registro eliminado correctamente.", "success");
      await this.loadData();
    } catch (error) {
      this.showAlert(error.message, "danger");
    }
  },

  showAlert(message, type) {
    const alert = document.getElementById("crudAlert");
    alert.className = `alert alert-${type}`;
    alert.textContent = message;
    setTimeout(() => alert.classList.add("d-none"), 4500);
  },

  label(value) {
    return value.replaceAll("_", " ").replace(/\b\w/g, (letter) => letter.toUpperCase());
  },

  formatValue(value) {
    if (value === null || value === undefined) return "";
    if (typeof value === "boolean") return value ? "Si" : "No";
    return String(value);
  },
};

document.addEventListener("DOMContentLoaded", () => CrudApp.init());
