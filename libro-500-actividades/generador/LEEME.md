# Generador · 500 Actividades de Terapia Ocupacional Infantil

Amplía el libro original de 300 actividades con 200 nuevas (301–500) en 6 áreas nuevas.

- `data_09.py` … `data_14.py`: contenido de las 200 actividades nuevas y sus ilustraciones.
- `ilus.py`: motor de ilustraciones (figuras, mesa, objetos) con el estilo del original.
- `libro.py`: plantilla de la tarjeta de actividad. `front.py`: portada, guías, índice y separadores.
- `build.py`: genera `out/front.pdf`, `out/parte2.pdf` y `out/parches.pdf` (pie "N / 500" y "ÁREA X DE 14" sobre las páginas originales).
- `merge.py`: une portada + páginas 7–314 del original (con parches) + parte 2.

Requisitos: el PDF original en `src/orig.pdf`, `npm i @fontsource/noto-sans`, Playwright (Chromium) y `pypdf`.
Uso: `python3 build.py && python3 merge.py`
