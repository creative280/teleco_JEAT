const Sidebar = {
  storageKey: "teleco-sidebar-expanded",

  init() {
    this.sidebar = document.getElementById("sidebar");
    this.toggle = document.getElementById("sidebarToggle");
    if (!this.sidebar || !this.toggle) return;

    const savedState = localStorage.getItem(this.storageKey) === "true";
    this.setExpanded(savedState);

    this.toggle.addEventListener("click", () => {
      this.setExpanded(!this.sidebar.classList.contains("expanded"));
    });
  },

  setExpanded(expanded) {
    this.sidebar.classList.toggle("expanded", expanded);
    this.toggle.setAttribute("aria-expanded", String(expanded));
    this.toggle.setAttribute("aria-label", expanded ? "Contraer menu" : "Desplegar menu");
    localStorage.setItem(this.storageKey, String(expanded));
  },
};

document.addEventListener("DOMContentLoaded", () => Sidebar.init());
