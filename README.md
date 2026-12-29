# Portafolio — Jhon Jairo Quenta Quisocala

Portafolio profesional estático (HTML, CSS y JavaScript, sin dependencias) enfocado en **UX/UI, análisis de datos y soporte tecnológico**.

## Estructura

```
portafolio/
├── index.html              # Página principal
├── css/styles.css          # Estilos
├── js/main.js              # Menú móvil, filtros, scrollspy, copiar correo
└── assets/
    └── CV_Jhon_Quenta.docx # CV descargable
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

- Reemplaza `assets/CV_Jhon_Quenta.docx` cuando actualices tu CV.
- Edita los textos directamente en `index.html`.
- Para publicar cambios: `git add .`, `git commit -m "..."`, `git push`.
