# INTELLIGENCE.md — Leitura Crítica Viva e Regra Anti-Rosa

## Regra Crítica de PDF (Skia / Chromium)
- **PROIBIDO CSS `linear-gradient(..., rgba(...))`, `radial-gradient(..., rgba(...))` ou `opacity < 1` sobre imagens em PDF:** O Skia PDF exporta esses layers como `/Pattern` Shading + `SMask` de transparência que vários leitores (Edge/PDF.js/mobile) compõem com tint magenta/rosa forte.
- **Solução definitiva já aplicada:** Pré-compor qualquer scrim escuro sobre foto em JPEG RGB 100% opaco via Pillow (`capa-baked-a4.jpg`, `contracapa-baked-a4.jpg`) e manter CSS de impressão 100% livre de `gradient` e `SMask`. Sempre rodar asserção PyMuPDF (`'/Pattern' not in xref` e `SMask == []`) nas páginas de capa/contracapa.

## Boas Práticas Consolidadas
- Ilustrações editoriais com margens internas (`ilust-01`..`06`) e mapas devem usar sempre `object-fit: contain` para zero recorte.
- `text_enricher.py` eleva drasticamente a escaneabilidade de apostilas densas sem alterar uma única palavra do conteúdo original do `.docx`.
