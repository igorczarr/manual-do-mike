# MEDIUM.md — Marcos Recentes e Roadmap Ativo

## Marcos Concluídos (2026-12-18)
1. **DNA Visual Dual-Polarity v1.0:** `tokens/design-tokens.json`, `tokens/tokens.css`, `docs/brand-dna.md` e memória em 4 camadas.
2. **Fábrica de Apostilas PDF v3.1 (Brasão PMBA Sem Fundo + Respiro Editorial Amplo + Anti-Rosa):**
   - **Correção Definitiva de Cor no PDF:** Capa, contracapa e brasões pré-compostos como JPEGs RGB 100% opacos (`capa-baked-a4.jpg`, `contracapa-baked-a4.jpg`, `emblema-mike-opaque.jpg`, `brasao-pmba-opaque.jpg`) e zero gradientes CSS `rgba()` / `SMask`, eliminando `/Pattern` shadings que causavam tint rosa em leitores de PDF.
   - **Brasão PMBA Isolado na Moldura (`brasao-pmba-opaque.jpg`):** Fundo branco e texto curvo externo removidos mantendo heráldica interna intacta sobre `#0A0A08` com anel duplo `#D4AF37`/`#A8841F`.
   - **41 Recursos Visuais Didáticos:** `30` diagramas vetoriais SVG (`diagrams_gerais.py`, `diagrams_especificos.py`, `diagrams_extras.py`) + `6` ilustrações editoriais tinta-e-ouro (`ilust-01`..`06`) + `5` pranchas fotográficas/cartográficas (`visual_registry.py`).
   - **Respiro Editorial (`apostila.css` + `pdf_builder.py`):** Margens A4 `24mm 22mm 23mm 22mm`, `9.8pt / 1.72`, remoção da compressão `.sec-intro`, HUD alinhado em `22mm`, espaçamentos amplos em listas, callouts, figuras e questões, Sumário fechado em 1 página.
   - **Piloto Entregue:** `output/Apostila_Completa_Soldado_PMBA.pdf` (75 páginas, 3964.6 KB, 119 bookmarks, 51 questões comentadas, 41/41 figuras, fontes embutidas).

## Como Gerar Novas Apostilas
```powershell
python scripts/gerar_apostila.py <arquivo.docx> -o output/<saida.pdf>
```
