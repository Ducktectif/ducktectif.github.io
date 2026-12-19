# ducktectif.github.io

Portfolio de ducktectif: https://ducktectif.github.io

- `content.py`: los textos de la web, en inglés y en español.
- `build.py`: genera la web en `docs/`, que es lo que publica GitHub Pages.
- `tools/assets.py`: prepara las imágenes y las fuentes a partir de `raw/` (no se sube).
- `src/`: el CSS y el JS.

Para cambiar algo: edita `content.py` o `src/`, ejecuta `python build.py` y sube los cambios.
- `src/montaje/`: el visor 3D del montaje del tamagotchi, ya compilado. Sale de `animacion-montaje/` en el repositorio del tamagotchi (`npm run web`); `build.py` lo copia a `docs/montaje/`.
- `docs/quackprints/`: la web de encargos de impresión 3D, oculta a propósito (lleva `noindex`). `build.py` no toca esta carpeta: se actualiza copiando los archivos del proyecto quackprints.
