// GetFoodies — Shared Navigation
(function() {
  const pages = [
    { id:'home',    href:'index.html',          icon:'📊', label:'Home' },
    { id:'orders',  href:'orders.html',         icon:'⚡', label:'Orders & Operations' },
    { id:'customers',href:'customers.html',     icon:'👥', label:'Customers' },
    { id:'marketing',href:'marketing.html',     icon:'📣', label:'Marketing' },
    { id:'menu',    href:'menu.html',           icon:'🍔', label:'Menu Management' },
    null, // divider
    { id:'appCustomization',href:'app-customization.html',icon:'🎨',label:'App Customization'},
    { id:'integrations',href:'integrations.html',icon:'🔌',label:'Integrations'},
    { id:'settings',href:'settings.html',       icon:'⚙️', label:'Settings' },
    { id:'support', href:'support.html',        icon:'🎧', label:'Support' },
  ];

  function buildNav(activePage) {
    let html = `<div class="brand">Get<span>Foodies</span></div>`;
    html += `<div class="nav-group">Operations</div>`;
    pages.slice(0,5).forEach(p => {
      if (!p) return;
      html += `<a class="nav-item ${p.id===activePage?'active':''}" href="${p.href}">
        <span class="icon">${p.icon}</span>${p.label}</a>`;
    });
    html += `<div class="nav-divider"></div>`;
    html += `<div class="nav-group">Platform</div>`;
    pages.slice(6).forEach(p => {
      if (!p) return;
      html += `<a class="nav-item ${p.id===activePage?'active':''}" href="${p.href}">
        <span class="icon">${p.icon}</span>${p.label}</a>`;
    });
    return html;
  }

  window.initNav = function(activePage) {
    const el = document.getElementById('sidebar');
    if (el) el.innerHTML = buildNav(activePage);

    // Topbar store pill & date
    const storeEl = document.getElementById('store-name');
    if (storeEl) storeEl.textContent = 'Mario\'s Pizzeria — Dublin';
  };
})();
