"""
Exporta todos los SVG de /assets/svg/ a PNG transparentes en /assets/png/
en los tamaños estándar:
  - 512px de ancho (512x512 para isotipos/avatares, proporcional para logos horizontales)
  - 1080px de ancho (1080x1080 para redes sociales, proporcional para horizontales)
  - 1920px de ancho (para banners, encabezados y presupuestos)

Requisitos (instalar cualquiera de estas librerías, recomendada resvg-py en Windows):
    pip install resvg-py
  o alternativamente:
    pip install cairosvg
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
SVG_DIR = ROOT_DIR / "assets" / "svg"
PNG_DIR = ROOT_DIR / "assets" / "png"

TARGET_WIDTHS = [512, 1080, 1920]


def parse_viewbox(svg_text: str) -> tuple[float, float]:
    """Obtiene el ancho y alto del viewBox del SVG para mantener la proporción exacta."""
    match = re.search(r'viewBox\s*=\s*["\']\s*[\d.\-]+\s+[\d.\-]+\s+([\d.]+)\s+([\d.]+)\s*["\']', svg_text)
    if not match:
        return 512.0, 512.0
    return float(match.group(1)), float(match.group(2))


def detect_renderer():
    """Detecta la librería de renderizado SVG disponible."""
    try:
        import resvg_py  # type: ignore

        def render_resvg(svg_path: Path, out_path: Path, width: int, height: int) -> None:
            svg_str = svg_path.read_text(encoding="utf-8")
            png_bytes = resvg_py.svg_to_bytes(
                svg_string=svg_str,
                width=width,
                height=height,
            )
            out_path.write_bytes(png_bytes)

        return "resvg-py", render_resvg
    except ImportError:
        pass

    try:
        import cairosvg  # type: ignore

        def render_cairo(svg_path: Path, out_path: Path, width: int, height: int) -> None:
            cairosvg.svg2png(
                url=str(svg_path),
                write_to=str(out_path),
                output_width=width,
                output_height=height,
            )

        return "cairosvg", render_cairo
    except (ImportError, OSError):
        pass

    return None, None


def main() -> int:
    if not SVG_DIR.exists():
        print(f"Error: no se encontró la carpeta {SVG_DIR}", file=sys.stderr)
        return 1

    renderer_name, render_fn = detect_renderer()
    if render_fn is None:
        print(
            "No se encontró un renderizador SVG instalado.\n"
            "Instalá 'resvg-py' (recomendado en Windows, sin dependencias externas):\n\n"
            "    pip install resvg-py\n",
            file=sys.stderr,
        )
        return 1

    PNG_DIR.mkdir(parents=True, exist_ok=True)
    svg_files = sorted(SVG_DIR.glob("*.svg"))

    if not svg_files:
        print(f"No se encontraron archivos .svg en {SVG_DIR}")
        return 0

    print(f"Usando motor: {renderer_name}")
    print(f"Exportando {len(svg_files)} archivos SVG a {PNG_DIR}...\n")

    exported_count = 0
    for svg_path in svg_files:
        svg_text = svg_path.read_text(encoding="utf-8")
        vb_w, vb_h = parse_viewbox(svg_text)
        aspect = vb_h / vb_w

        for width in TARGET_WIDTHS:
            height = round(width * aspect)
            size_label = f"{width}x{height}"
            out_name = f"{svg_path.stem}-{size_label}.png"
            out_path = PNG_DIR / out_name

            render_fn(svg_path, out_path, width, height)
            print(f"  [OK] {out_name}")
            exported_count += 1

    print(f"\nListo: {exported_count} archivos PNG generados en {PNG_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
