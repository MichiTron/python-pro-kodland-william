// Interfaz del explorador: pide los datos al servidor Flask y los pinta.
const out = document.getElementById('out');
const formulario = document.getElementById('f');
const campo = document.getElementById('q');
const selTipo = document.getElementById('tipo');
let ultimaBusqueda = null;
let reloj, ctrl;

// Escapa el texto de la API antes de meterlo en el HTML (evita XSS)
const ENTIDADES = {
  '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;',
};
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ENTIDADES[c]);

const img = o => {
  const u = (o.images || o.album?.images || [])[0]?.url;
  return u ? `<img src="${esc(u)}" alt="" loading="lazy">`
    : '<div class="ph"></div>';
};

const mmss = ms => {
  const segundos = String(Math.floor(ms / 1000) % 60).padStart(2, '0');
  return `${Math.floor(ms / 60000)}:${segundos}`;
};

const mensaje = texto => `<p class="msg">${esc(texto)}</p>`;

// Cancela lo que esté pendiente para que una respuesta vieja
// no pise lo que hay en pantalla
function nuevaPeticion() {
  clearTimeout(reloj);
  ctrl?.abort();
  ctrl = new AbortController();
  return ctrl.signal;
}

async function pedir(url, signal) {
  const r = await fetch(url, { signal });
  const d = await r.json();
  if (!r.ok) throw new Error(d.error || 'Error');
  return d;
}

async function buscar() {
  const q = campo.value.trim();
  const tipo = selTipo.value;
  const signal = nuevaPeticion();
  if (q.length < 2) {
    out.innerHTML = mensaje('Escribe al menos 2 letras.');
    return;
  }
  out.innerHTML = mensaje('Buscando…');
  try {
    const url = `/api/buscar?q=${encodeURIComponent(q)}&tipo=${tipo}`;
    const { items, aproximado } = await pedir(url, signal);
    ultimaBusqueda = { q, tipo };
    mostrarResultados(items, tipo);
    if (aproximado) {
      out.insertAdjacentHTML('afterbegin',
        '<p class="msg" style="padding:0 0 1rem">No hay coincidencia '
        + 'exacta. Resultados parecidos; revisa la ortografía.</p>');
    }
  } catch (err) {
    if (err.name !== 'AbortError') out.innerHTML = mensaje(err.message);
  }
}

formulario.addEventListener('submit', e => {
  e.preventDefault();
  buscar();
});
// Búsqueda mientras se escribe: espera una pausa de 600 ms
campo.addEventListener('input', () => {
  clearTimeout(reloj);
  reloj = setTimeout(buscar, 600);
});
selTipo.addEventListener('change', () => campo.value.trim() && buscar());

function tarjetaResultado(o, tipo) {
  const sub = tipo === 'artist'
    ? `Popularidad ${esc(o.popularity ?? '–')}`
    : (o.artists || []).map(a => esc(a.name)).join(', ');
  const aid = tipo === 'artist' ? o.id : o.artists?.[0]?.id;
  return `<div class="card" tabindex="0" role="button"
    data-artist="${esc(aid)}">${img(o)}<b>${esc(o.name)}</b>
    <small>${sub}</small></div>`;
}

function mostrarResultados(items, tipo) {
  if (!items.length) {
    out.innerHTML = mensaje('Sin resultados.');
    return;
  }
  const tarjetas = items.map(o => tarjetaResultado(o, tipo)).join('');
  out.innerHTML = `<div class="grid">${tarjetas}</div>`;
  out.querySelectorAll('.card').forEach(c => {
    c.onclick = () => c.dataset.artist && abrirArtista(c.dataset.artist);
    // Enter o espacio hacen lo mismo que el clic
    c.onkeydown = e => {
      if (e.key === 'Enter' || e.key === ' ') {
        e.preventDefault();
        c.click();
      }
    };
  });
}

function filaCancion(t, i) {
  const explicita = t.explicit
    ? '<span class="explicito" title="Letra explícita">E</span>' : '';
  const audio = t.preview_url
    ? `<audio controls preload="none" src="${esc(t.preview_url)}"></audio>`
    : '<small style="color:var(--mute)">sin preview</small>';
  return `<div class="track"><span class="n">${i + 1}</span>
    <div class="t">${esc(t.name)}${explicita}
      <small>${esc(t.album?.name || '')} · ${mmss(t.duration_ms)}</small>
    </div>${audio}</div>`;
}

function tarjetaAlbum(al) {
  const anio = (al.release_date || '').slice(0, 4);
  return `<div class="card" style="cursor:default">${img(al)}
    <b>${esc(al.name)}</b>
    <small>${esc(anio)} · ${esc(al.album_type)}</small></div>`;
}

// Los álbumes tardan más, así que se cargan después de la ficha
async function cargarAlbumes(id, signal) {
  const caja = document.getElementById('albumes');
  try {
    const { items } = await pedir(`/api/artista/${id}/albumes`, signal);
    caja.innerHTML = items.map(tarjetaAlbum).join('')
      || mensaje('Sin álbumes.');
  } catch (err) {
    if (err.name !== 'AbortError') caja.innerHTML = mensaje(err.message);
  }
}

function fichaArtista(a, canciones) {
  const links = Object.entries(a.external_urls || {})
    .filter(([, u]) => /^https:\/\//.test(u))
    .map(([k, u]) => `<a href="${esc(u)}" target="_blank"
      rel="noopener">${esc(k.replace('_', ' '))}</a>`)
    .join('');
  const pais = a.country_code ? '· ' + esc(a.country_code) : '';
  const generos = (a.genres || []).map(g => `<span>${esc(g)}</span>`).join('');
  return `
    <button class="back" id="back">Volver</button>
    <div class="hero">${img(a)}<div>
      <h2>${esc(a.name)}</h2>
      <p style="color:var(--mute)">${esc(a.bio || '')} ${pais}</p>
      <div class="tags">${generos}</div>
      <p style="margin-top:.6rem">${links}</p>
    </div></div>
    <h3>Canciones más populares</h3>
    ${canciones.map(filaCancion).join('') || mensaje('Sin canciones.')}
    <h3>Álbumes</h3>
    <div class="grid" id="albumes">${mensaje('Cargando álbumes…')}</div>`;
}

async function abrirArtista(id) {
  const signal = nuevaPeticion();
  out.innerHTML = mensaje('Cargando artista…');
  try {
    const datos = await pedir(`/api/artista/${id}`, signal);
    out.innerHTML = fichaArtista(datos.artista, datos.canciones);
    cargarAlbumes(id, signal);
    document.getElementById('back').onclick = () => ultimaBusqueda
      ? formulario.requestSubmit() : (out.innerHTML = '');
    // un solo audio a la vez
    const audios = out.querySelectorAll('audio');
    audios.forEach(au => {
      au.onplay = () => audios.forEach(o => o !== au && o.pause());
    });
  } catch (err) {
    if (err.name !== 'AbortError') out.innerHTML = mensaje(err.message);
  }
}
