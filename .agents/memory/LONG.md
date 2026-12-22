# LONG.md — DNA Permanente do Projeto Manual do Mike

## 1. Identidade e Arquétipo
- **Marca:** Manual do Mike — Carreiras Policiais (`https://manualdomike.com.br/`)
- **Arquétipo Estético:** **Precisão Tática / Briefing Operacional** (disciplina policial, contraste extremo, geometria cortada a laser, telemetria HUD).
- **Sistema Dual-Polarity (Decisão Arquitetural Definitiva):**
  1. **Dark Tactical (SSOT):** Web, landing pages, capas, divisórias de disciplina (`Heading1`) e cabeçalhos de tabela.
  2. **Paper Tactical:** Miolo editorial de leitura longa e impressão A4 (garantindo conforto visual e economia de toner sem perder a identidade tática).
- **Fontes da Verdade no Workspace:**
  - Bíblia de Marca & Blueprint Editorial: `docs/brand-dna.md`
  - Tokens Estruturados: `tokens/design-tokens.json`
  - CSS Variables (Web & Print): `tokens/tokens.css`

## 2. Tokens Imutáveis (Resumo SSOT)
- **Dark Tactical:** `--bg: #0A0A08`, `--bg-2: #0E0E0B`, `--panel: #141410`, `--panel-2: #1A1914`, `--text: #ECE7DC`, `--soft: #B9B3A6`, `--muted: #8A8477`, `--dim: #5E594F` (decorativo), `--gold: #D4AF37`, `--gold-l: #ECD27A`, `--gold-ll: #F5E3A1`, `--gold-d: #A8841F`, `--gold-dd: #4A3A10`, `--red: #E5765C`.
- **Paper Tactical:** `surface: #FFFFFF`, `surfaceWarm: #F8F6F1`, `panelTint: #F2EFE6`, `ink: #0A0A08`, `inkSoft: #2E2C24`, `inkMuted: #5E594F`, `goldAccent: #D4AF37` (filetes/barras/badges), `goldInk: #7A5E0F` (texto/índices), `alertInk: #B53D22`, `alertBg: #FDF2EF`.
- **Tipografia:** `--head: 'Chakra Petch'` (display uppercase, 500–700) · `--mono: 'JetBrains Mono'` (HUD `[ 0N ]`, tags, metadados, 400/500/700) · `--sans: 'Archivo'` (corpo editorial, 400–800). Fallbacks DOCX: `Bahnschrift`, `Consolas`, `Calibri`.
- **Geometria:** Zero arredondamento estrutural (`border-radius: 0`), chanfros 45° (`clip-path` 7–12px), cantoneiras `.bk` (`12×12px` ouro), HUD `[ 0N ] CATEGORIA // SUBTÍTULO`, botão tático `.tac` e `--ease: cubic-bezier(.2,.8,.2,1)`.

## 3. Regras Invioláveis de Design
1. **Proibido azul genérico** ou paletas corporativas fora do sistema obsidian/ouro/pergaminho.
2. **Proibido `#D4AF37` como cor de texto sobre papel claro** (`2.10:1`); usar sempre `goldInk (#7A5E0F)` para texto e manter `#D4AF37` em filetes, barras e badges com texto `#0A0A08`.
3. **Preservar o brasão Pitbull intacto:** nunca recolorir ou distorcer `logo-96.png`; em fundo escuro/dourado preferir a variante harmonizada (`emblema-mike.webp`) ou vetor oficial.
4. **Tom de voz operacional:** direto, técnico, imperativo, alinhado ao léxico do site (`BRIEFING`, `ARSENAL`, `MATERIAL DE APOIO`, `INTERROGATÓRIO`).
