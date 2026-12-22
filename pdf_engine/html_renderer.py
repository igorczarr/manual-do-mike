"""Renderizador HTML5 + CSS Paged Media para Apostilas Manual do Mike."""

from __future__ import annotations

import base64
from copy import deepcopy
from pathlib import Path
from typing import Any

from jinja2 import Environment, FileSystemLoader, select_autoescape

from .docx_parser import ParsedDocument, SectionData
from .visual_registry import build_section_visuals, load_cover_assets

ROOT_DIR = Path(__file__).resolve().parent.parent
TEMPLATES_DIR = Path(__file__).resolve().parent / "templates"
TOKENS_CSS_PATH = ROOT_DIR / "tokens" / "tokens.css"
APOSTILA_CSS_PATH = TEMPLATES_DIR / "apostila.css"
FONTS_DIR = ROOT_DIR / "assets" / "fonts"


def _build_local_fonts_css() -> str:
    specs = [
        ("Archivo", "normal", 400, "Archivo-400.ttf"),
        ("Archivo", "italic", 400, "Archivo-400italic.ttf"),
        ("Archivo", "normal", 500, "Archivo-500.ttf"),
        ("Archivo", "normal", 600, "Archivo-600.ttf"),
        ("Archivo", "normal", 700, "Archivo-700.ttf"),
        ("Chakra Petch", "normal", 500, "ChakraPetch-500.ttf"),
        ("Chakra Petch", "normal", 600, "ChakraPetch-600.ttf"),
        ("Chakra Petch", "normal", 700, "ChakraPetch-700.ttf"),
        ("JetBrains Mono", "normal", 400, "JetBrainsMono-400.ttf"),
        ("JetBrains Mono", "normal", 500, "JetBrainsMono-500.ttf"),
        ("JetBrains Mono", "normal", 700, "JetBrainsMono-700.ttf"),
    ]
    rules: list[str] = []
    for family, style, weight, filename in specs:
        fpath = FONTS_DIR / filename
        if fpath.exists():
            b64 = base64.b64encode(fpath.read_bytes()).decode("ascii")
            rules.append(
                f"@font-face {{ font-family: '{family}'; font-style: {style}; "
                f"font-weight: {weight}; font-display: block; "
                f"src: url('data:font/ttf;base64,{b64}') format('truetype'); }}"
            )
    return "\n".join(rules)


def _load_emblem_data_uri() -> str:
    candidates = [
        (ROOT_DIR / "assets" / "emblema-mike.webp", "image/webp"),
        (ROOT_DIR / "assets" / "logo.webp", "image/webp"),
        (ROOT_DIR / "logo-96.png", "image/png"),
    ]
    for path, mime in candidates:
        if path.exists():
            b64 = base64.b64encode(path.read_bytes()).decode("ascii")
            return f"data:{mime};base64,{b64}"
    return ""


def _inject_visuals(sections: list[SectionData]) -> tuple[list[SectionData], int]:
    """Insere diagramas SVG e pranchas fotográficas/cartográficas ao fim de cada tópico correspondente."""
    vis_map = build_section_visuals()
    enriched: list[SectionData] = []
    fig_total = 0

    for sec in sections:
        sec_copy = deepcopy(sec)
        if not sec_copy.blocks:
            enriched.append(sec_copy)
            continue

        new_blocks: list[dict[str, Any]] = []
        active_key: str | None = None

        def flush_visuals() -> None:
            nonlocal fig_total
            if active_key and (sec_copy.sec_id, active_key) in vis_map:
                for fig in vis_map[(sec_copy.sec_id, active_key)]:
                    new_blocks.append({"type": "visual_figure", "fig": fig})
                    fig_total += 1

        for blk in sec_copy.blocks:
            if blk["type"] == "h2":
                flush_visuals()
                active_key = blk["code"] if blk.get("code") else blk.get("title", "")
            new_blocks.append(blk)

        flush_visuals()
        sec_copy.blocks = new_blocks
        # Telemetria real para cabeçalho do capítulo
        topics_n = sum(1 for b in new_blocks if b["type"] == "h2" and not b.get("is_drill"))
        q_n = sum(1 for b in new_blocks if b["type"] == "question")
        v_n = sum(1 for b in new_blocks if b["type"] == "visual_figure")
        meta_parts: list[str] = []
        if topics_n:
            meta_parts.append(f"{topics_n} tópicos")
        if q_n:
            meta_parts.append(f"{q_n} questões")
        if v_n:
            meta_parts.append(f"{v_n} recursos visuais")
        sec_copy.meta_summary = " · ".join(meta_parts)  # type: ignore[attr-defined]
        enriched.append(sec_copy)

    return enriched, fig_total


def render_html(doc: ParsedDocument, page_map: dict[str, str] | None = None) -> str:
    env = Environment(
        loader=FileSystemLoader(str(TEMPLATES_DIR)),
        autoescape=select_autoescape(["html"]),
    )
    template = env.get_template("apostila.html")
    sections_with_visuals, total_figures = _inject_visuals(doc.sections)
    toc_sections = [s for s in sections_with_visuals if s.kind != "toc"]

    return template.render(
        doc=doc,
        sections=sections_with_visuals,
        toc_sections=toc_sections,
        total_figures=total_figures,
        page_map=page_map or {},
        fonts_css=_build_local_fonts_css(),
        tokens_css=TOKENS_CSS_PATH.read_text(encoding="utf-8"),
        apostila_css=APOSTILA_CSS_PATH.read_text(encoding="utf-8"),
        emblem_data_uri=_load_emblem_data_uri(),
        cover_assets=load_cover_assets(),
    )
