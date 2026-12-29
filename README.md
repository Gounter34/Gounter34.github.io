# Portafolio — Jhon Jairo Quenta Quisocala

Portafolio profesional estático (HTML, CSS y JavaScript, sin dependencias) enfocado en **UX/UI, análisis de datos y soporte tecnológico**.

## Estructura

```
portafolio/
├── index.html              # Página principal
├── css/styles.css          # Estilos
├── js/main.js              # Menú móvil, filtros, scrollspy, copiar correo
├── scripts/build_cv.py     # Genera el CV en formato Harvard (docx)
└── assets/
    ├── CV_Jhon_Quenta.pdf  # CV descargable (PDF, 1 página)
    ├── CV_Jhon_Quenta.docx # CV editable (Word)
    ├── og-image.png        # Miniatura para compartir en redes
    └── linkedin-banner.png # Banner de LinkedIn
```

## Ver en local

Abre `index.html` en el navegador (doble clic). No requiere servidor ni build.

## Publicar en GitHub Pages

### Opción A — Sitio raíz (recomendado): `https://gounter34.github.io/`

1. Crea en GitHub un repositorio público llamado exactamente `Gounter34.github.io`.
2. Sube el contenido de esta carpeta a la raíz del repo (no la carpeta `portafolio` dentro de otra).
3. En **Settings → Pages**, verifica que la fuente sea `Deploy from a branch`, rama `main`, carpeta `/ (root)`.
4. En 1–2 minutos estará disponible en `https://gounter34.github.io/`.

### Opción B — Repositorio de proyecto: `https://gounter34.github.io/portafolio/`

1. Crea un repositorio público llamado `portafolio`.
2. Sube el contenido de esta carpeta a la raíz.
3. En **Settings → Pages**, elige rama `main` y carpeta `/ (root)`.
4. Estará disponible en `https://gounter34.github.io/portafolio/`.

Las rutas del sitio son relativas, así que funcionan en ambas opciones.

## Actualizar

- Edita y regenera el CV con `python scripts/build_cv.py` (actualiza `assets/CV_Jhon_Quenta.docx` y la copia en `Downloads`). Exporta el PDF y reemplaza `assets/CV_Jhon_Quenta.pdf`.
- Edita los textos directamente en `index.html`.
- Para publicar cambios: `git add .`, `git commit -m "..."`, `git push`.
