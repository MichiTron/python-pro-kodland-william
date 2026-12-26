# Primer sprint de EstudiaConmigo (actividad 132070)

Duración: 2 semanas (10 días de trabajo). Es el primer sprint del proyecto.

## Objetivo

Un estudiante sube una foto de sus apuntes desde el celular y recibe el texto extraído, un resumen y
5 preguntas para repasar.

## Historias de usuario

| N.º | Historia | Criterio de aceptación |
|---|---|---|
| H1 | Como estudiante quiero subir una foto de mis apuntes para no tener que copiarlos. | Acepta JPG y PNG de hasta 10 MB; con otro archivo muestra un mensaje claro. |
| H2 | Como estudiante quiero que la app lea mi letra para trabajar con el texto. | En 10 fotos legibles de prueba, al menos 8 de cada 10 palabras salen bien. |
| H3 | Como estudiante quiero corregir el texto leído para que el resumen no herede errores. | El texto se puede editar y guardar antes de generar el resumen. |
| H4 | Como estudiante quiero un resumen para repasar rápido. | Máximo 8 líneas y sin datos que no estén en el apunte. |
| H5 | Como estudiante quiero 5 preguntas para saber si entendí. | Salen exactamente 5 y cada respuesta se muestra al tocarla. |
| H6 | Como estudiante quiero saber qué pasó si algo falla. | Con foto ilegible o sin conexión al servicio aparece qué hacer. |

## Reparto

| Persona | Tareas del sprint | Historias |
|---|---|---|
| Product Owner | Conseguir 10 fotos de apuntes con permiso, aclarar criterios y aceptar cada historia. | Todas |
| Scrum Master | Planning, daily de 15 minutos, review, retrospectiva y bloqueos (claves de los servicios). | Todas |
| Backend Flask | Ruta para subir la foto, guardado y conexión entre visión, texto y pantallas. | H1, H3, H6 |
| Backend lenguaje natural | Generar el resumen y las 5 preguntas, y revisar que no inventen. | H4, H5 |
| Visión por ordenador | Enviar la foto al reconocimiento de texto, medir aciertos y mejorar la imagen. | H2 |
| Frontend y móvil | Pantallas de subir, corregir y ver el resultado, adaptadas al celular. | H1, H3, H5 |
| Diseñador UX | Prototipo en papel, textos de error y prueba con estudiantes. | H1, H6 |

## Calendario

| Semana | Día | Trabajo | Se puede ver al final del día |
|---|---|---|---|
| 1 | Lunes | Planning y dibujo de las pantallas | Historias elegidas y prototipo en papel |
| 1 | Martes | Subir la foto (H1) | La foto llega al servidor |
| 1 | Miércoles | Leer el texto (H2) | Primer texto extraído |
| 1 | Jueves | Corregir el texto (H3) | Pantalla para editarlo |
| 1 | Viernes | Prueba con las 10 fotos (H2) | Porcentaje de palabras correctas |
| 2 | Lunes | Resumen (H4) | Resumen de un apunte real |
| 2 | Martes | 5 preguntas (H5) | Cuestionario en pantalla |
| 2 | Miércoles | Errores y vista en celular (H6) | Recorrido completo en un teléfono |
| 2 | Jueves | Pruebas con estudiantes | Lista de fallos y arreglos urgentes |
| 2 | Viernes | Review y retrospectiva | Demostración y una mejora para el sprint 2 |

## Definición de terminado

Una historia está terminada cuando:

- cumple su criterio de aceptación;
- se probó en un celular;
- el código está en GitHub y otra persona lo revisó;
- las claves de los servicios no aparecen en el repositorio;
- el Product Owner la aceptó.

## Riesgos

| Riesgo | Qué hago |
|---|---|
| La letra a mano no se lee bien. | Medir desde el miércoles de la semana 1; pedir fotos con buena luz y dejar corregir el texto. |
| El resumen o las preguntas inventan datos. | Usar solo el texto del apunte y comparar a mano los resultados de las 10 fotos. |
| El servicio de IA falla o cuesta demasiado. | Mensaje claro, límite de fotos por día y revisar el gasto en cada review. |
| Los apuntes traen datos personales de menores. | Pedir permiso, no publicar las fotos y borrarlas después de las pruebas. |
| No alcanza el tiempo. | Sacar primero H6 parcial o mejoras de diseño; la foto, el resumen y las preguntas no se recortan. |
