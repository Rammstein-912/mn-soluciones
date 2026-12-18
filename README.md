# Pack de Identidad de Marca — MN Soluciones

Identidad visual minimalista y geométrica para **MN Soluciones** (Servicio Técnico de Celulares y PC — San Martín, Mendoza).

## Estructura del proyecto

```text
MN Soluciones/
├── assets/
│   ├── svg/                     # Material oficial definitivo (v1 Anillo Abierto)
│   ├── png/                     # Carpeta de salida para PNG transparentes exportados
│   └── opcional-futuro/         # Variantes de Barra de Carga guardadas a futuro
├── scripts/
│   └── export-png.py            # Script automático de exportación SVG → PNG
├── brand-guide.html             # Manual de marca interactivo (abrir en el navegador)
├── index.html                   # Copia para publicación directa en GitHub Pages
└── README.md
```

## Qué archivo usar en cada caso

| Uso | Archivo recomendado | Notas |
| --- | --- | --- |
| **Perfil Instagram / WhatsApp (Oscuro)** | `avatar-anillo-oscuro.svg` | Exportar a `1080x1080`. Margen de aire listo para recorte circular 1:1. |
| **Perfil Instagram / WhatsApp (Claro)** | `avatar-anillo-claro.svg` | Alternativa sobre fondo blanco (`#FFFFFF`). |
| **Presupuestos, facturas y PDFs claros** | `logo-horizontal-claro.svg` | Para encabezados en papel o fondo blanco. En PNG usar `1920px` de ancho. |
| **Banners, flyers o fondos oscuros** | `logo-horizontal-oscuro.svg` | Diseñado para Azul Profundo (`#0B2545`) o Grafito (`#111827`). |
| **Estampado, sellos o grabado láser** | `logo-mono-negro.svg` | Versión 100% negra a una sola tinta. |
| **Marca de agua sobre fotos** | `logo-mono-blanco.svg` | Versión 100% blanca para superponer con opacidad en fotos de reparaciones. |
| **Stickers o sello sin texto** | `isotipo-anillo.svg` | Isotipo oficial de MN Soluciones. |
| **Pestaña del navegador (Web)** | `favicon.svg` | Versión simplificada de trazo grueso legible en tamaños pequeños. |

## Cómo ver el manual de marca

Abrí `brand-guide.html` en tu navegador para ver el isotipo, logotipos, paleta de colores con copiado rápido, tipografías, simulador de Instagram/WhatsApp y tarjeta de presentación.

## Cómo exportar todos los SVG a PNG

1. Instalá el renderizador SVG (una sola vez):
   ```powershell
   pip install resvg-py
   ```
2. Ejecutá el script desde la raíz del proyecto:
   ```powershell
   python scripts/export-png.py
   ```
