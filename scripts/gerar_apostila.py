"""CLI da Fábrica de Apostilas Manual do Mike (.docx -> .pdf)."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from pdf_engine.pdf_builder import build_pdf, render_previews  # noqa: E402


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Gera apostila em PDF diagramada no padrão Manual do Mike a partir de um .docx."
    )
    parser.add_argument("docx", type=Path, help="Caminho do arquivo .docx de entrada.")
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        default=None,
        help="Caminho do PDF de saída (padrão: output/<nome>.pdf).",
    )
    parser.add_argument(
        "--preview-dir",
        type=Path,
        default=None,
        help="Diretório opcional para exportar PNGs de prévia para QA visual.",
    )
    parser.add_argument(
        "--preview-pages",
        type=str,
        default=None,
        help="Lista de páginas separadas por vírgula para renderizar prévia (ex: 1,2,3,4).",
    )
    args = parser.parse_args()

    if not args.docx.exists():
        print(f"ERRO: Arquivo não encontrado: {args.docx}", file=sys.stderr)
        return 1

    out_pdf = args.output or (ROOT_DIR / "output" / f"{args.docx.stem}.pdf")
    result = build_pdf(args.docx, out_pdf)

    print(f"PDF gerado: {result.output_pdf}")
    print(f"Paginas: {result.total_pages} | Tamanho: {result.file_size_bytes / 1024:.1f} KB | Questoes: {result.total_questions}")
    print(f"Fontes embutidas: {', '.join(result.embedded_fonts)}")
    print(f"Sumario resolvido ({len(result.page_map)} secoes): {result.page_map}")

    if args.preview_dir:
        pages = [int(x.strip()) for x in args.preview_pages.split(",")] if args.preview_pages else None
        previews = render_previews(result.output_pdf, args.preview_dir, pages=pages)
        print(f"Previas geradas ({len(previews)}): {[p.name for p in previews]}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
