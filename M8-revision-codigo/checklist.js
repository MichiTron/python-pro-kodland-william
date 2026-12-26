// Cuenta las casillas marcadas y las recuerda al volver a abrir la página.
const CLAVE = 'hoja-de-revision';
const casillas = [...document.querySelectorAll('input[type="checkbox"]')];
// Cada marca se guarda por el texto del punto, así reordenar no la mueve
const texto = casilla => casilla.parentElement.textContent.trim();

function actualizar() {
  const marcadas = casillas.filter(c => c.checked);
  document.getElementById('total').textContent = marcadas.length;
  document.getElementById('maximo').textContent = casillas.length;
  const barra = document.getElementById('barra');
  barra.max = casillas.length;
  barra.value = marcadas.length;

  document.querySelectorAll('section').forEach(seccion => {
    const propias = seccion.querySelectorAll('input');
    const hechas = seccion.querySelectorAll('input:checked');
    seccion.querySelector('.cuenta').textContent =
      `${hechas.length} de ${propias.length}`;
  });

  document.getElementById('sello').textContent =
    marcadas.length === casillas.length ? 'Revisado' : '';
  localStorage.setItem(CLAVE, JSON.stringify(marcadas.map(texto)));
}

const guardadas = JSON.parse(localStorage.getItem(CLAVE) || '[]');
casillas.forEach(c => {
  c.checked = guardadas.includes(texto(c));
  c.addEventListener('change', actualizar);
});

document.getElementById('borrar').addEventListener('click', () => {
  casillas.forEach(c => { c.checked = false; });
  actualizar();
});

actualizar();
