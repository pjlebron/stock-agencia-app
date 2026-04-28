const WHATSAPP_NUMBER = '541154091010';
const CONTACT_NAME = 'Pablo';

function buildWhatsAppUrl(message) {
  return `https://wa.me/${WHATSAPP_NUMBER}?text=${encodeURIComponent(message)}`;
}

function setupCarButtons() {
  const buttons = document.querySelectorAll('[data-car]');

  buttons.forEach((button) => {
    const carName = button.getAttribute('data-car');
    const message = `Hola ${CONTACT_NAME}, me interesa el ${carName}. ¿Sigue disponible?`;
    button.setAttribute('href', buildWhatsAppUrl(message));
  });
}

function setupLeadForm() {
  const form = document.getElementById('lead-form');
  if (!form) return;

  form.addEventListener('submit', (event) => {
    event.preventDefault();

    const formData = new FormData(form);
    const nombre = formData.get('nombre');
    const telefono = formData.get('telefono');
    const interes = formData.get('interes');
    const presupuesto = formData.get('presupuesto');
    const usado = formData.get('usado');

    const message = `Hola ${CONTACT_NAME}, te envío mi consulta:
` +
      `Nombre: ${nombre}
` +
      `Teléfono: ${telefono}
` +
      `Auto de interés: ${interes}
` +
      `Presupuesto: ${presupuesto}
` +
      `¿Tiene usado para entregar?: ${usado}`;

    window.open(buildWhatsAppUrl(message), '_blank', 'noopener');
  });
}

function setupMobileMenu() {
  const toggle = document.getElementById('menu-toggle');
  const nav = document.getElementById('nav');
  if (!toggle || !nav) return;

  toggle.addEventListener('click', () => {
    nav.classList.toggle('open');
    const expanded = nav.classList.contains('open');
    toggle.setAttribute('aria-expanded', expanded.toString());
  });

  nav.querySelectorAll('a').forEach((link) => {
    link.addEventListener('click', () => {
      nav.classList.remove('open');
      toggle.setAttribute('aria-expanded', 'false');
    });
  });
}

function setYear() {
  const year = document.getElementById('year');
  if (year) year.textContent = new Date().getFullYear().toString();
}

setupCarButtons();
setupLeadForm();
setupMobileMenu();
setYear();
