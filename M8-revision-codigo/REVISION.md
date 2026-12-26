# Revisión de código: Explorador de Música (actividad 132066)

El tutor iba a enviar el proyecto de un compañero, pero no me llegó, así que
revisé uno mío con la lista de clase, como si lo hubiera escrito otra persona.

Archivo revisado: `M9-api/musica_pagina.py` (buscador de música con Flask).
Los números de línea son de la versión revisada, guardada en
[musica_pagina_antes.txt](musica_pagina_antes.txt). La versión corregida está en
[M9-api](../M9-api).

## Lo que está bien

- La clave de la API solo la usa el servidor; el navegador nunca la recibe.
- El texto que llega de la API pasa por `esc()` antes de entrar en la página, y
  el `artist_id` se valida con `ID_RE` (línea 17).
- La búsqueda mientras se escribe espera una pausa y cancela la petición
  anterior (líneas 165-181), y los álbumes se cargan aparte porque son lentos.

## Comentarios

Gravedad: **alta** (arreglar antes de compartir), **media** (falla en algún
caso), **baja** (claridad).

### 1. Línea 232, `debug=True` (alta)
El modo depuración abre un depurador que permite ejecutar código desde el
navegador (protegido por un PIN). No debe quedar activado al compartir.

```python
app.run(port=5001)
```

### 2. Línea 15, `API_KEY` (alta, ya corregido)
La clave estaba escrita en el código como valor por defecto y habría terminado
en un repositorio público. Ya se corrigió: se importa de `config.py`, que está
en `.gitignore`. Queda un detalle: `API_KEY` solo repite a `AUDIOMETA_KEY`.

```python
HEADERS = {"Authorization": f"Bearer {AUDIOMETA_KEY}"}
```

### 3. Líneas 44 y 55-59, `q` y `variantes` (media)
El texto no tiene límite de tamaño y cada palabra genera hasta tres llamadas.
Una frase de 30 palabras largas distintas pide hasta 91 búsquedas y agota el
límite de la API.

```python
if len(texto) > MAX_LETRAS:
    return jsonify(error=f"Máximo {MAX_LETRAS} letras."), 400
for palabra in texto.split()[:MAX_PALABRAS]:
```

### 4. Líneas 194-224, `abrirArtista` (media)
La ficha no usa `ctrl`. Si se abre un artista y se busca otra cosa antes de que
responda, la ficha aparece encima de los resultados nuevos. Lo reproduje en el
navegador con una API simulada que tardaba un segundo.

```js
const signal = nuevaPeticion();  // cancela lo pendiente
const datos = await pedir(`/api/artista/${id}`, signal);
```

### 5. Líneas 136-141 y 189-191, `.card` (media)
Las tarjetas son `div` con `onclick`: con el teclado no se puede entrar en un
artista. El campo y el desplegable tampoco tienen etiqueta.

```js
`<div class="card" tabindex="0" role="button">`
c.onkeydown = e => { if (e.key === 'Enter') c.click(); };
```

### 6. Líneas 28 y 74-84, `["items"]` y `["tracks"]` (media)
Si la API responde sin ese campo, salta `KeyError`, Flask devuelve un error 500
en HTML y la página no puede leerlo como JSON.

```python
if clave not in datos:
    raise requests.RequestException(f"Falta '{clave}' en la respuesta")
```

### 7. Líneas 92-228, `PAGE` (media)
HTML, CSS y JavaScript están dentro de una cadena de Python: no hay colores en
el editor y hay que escribir `\\/` para obtener `\/` (línea 198). Propongo
`templates/` y `static/`, como en los proyectos de `M3-flask`.

```python
return render_template("index.html")
```

### 8. Líneas 49-59, `qn`, `punt`, `w`, `v`, `ex` (baja)
Los nombres obligan a adivinar y `punt` es una lambda guardada en una variable.
Además, `flake8` da 51 avisos en el archivo, casi todos por líneas largas.

```python
def parecido(texto, item):
    return difflib.SequenceMatcher(
        None, texto.lower(), item["name"].lower()).ratio()
```

### 9. Líneas 48, 52, 59 y 63, `20`, `0.8`, `30`, `0.7` (baja)
No se sabe qué significa cada número ni cuál cambiar.

```python
PARECIDO_BUENO = 0.8
PARECIDO_MINIMO = 0.7
```

### 10. Líneas 119 y 211, detalles de la ficha (baja)
Un artista sin foto muestra un cuadrado enorme, porque el tamaño de 180 px solo
se aplica a `img` y no a `.ph`. La marca de letra explícita es un emoji, que se
ve distinto en cada equipo.

```css
.hero img, .hero .ph { width:180px; height:180px; border-radius:50%; }
```

### 11. Línea 26, `lru_cache` (baja)
Las búsquedas guardadas no caducan: mientras el servidor siga encendido no
aparecen canciones nuevas. Se podría vaciar la caché cada cierto tiempo.

```python
_buscar_cache.cache_clear()
```

### 12. Todo el archivo, sin pruebas (baja)
No hay forma rápida de saber si un cambio rompe algo. Propongo un archivo con
`assert`, `app.test_client()` y la API simulada, y más adelante pruebas
automáticas en un navegador para el JavaScript.

```python
assert cliente.get("/api/artista/malo").status_code == 400
```
