# Bíblia de Marca & Design System — Manual do Mike

> **SSOT Web:** `https://manualdomike.com.br/` · **Extração:** 2026-12-17 · **Versão:** `1.0.0`
> **Arquivos de Token:** [design-tokens.json](file:///c:/Users/igorc/OneDrive/Desktop/manual-do-mike/tokens/design-tokens.json) · [tokens.css](file:///c:/Users/igorc/OneDrive/Desktop/manual-do-mike/tokens/tokens.css)

---

## 1. Posicionamento e Arquétipo Estético

- **Arquétipo:** **Precisão Tática / Briefing Operacional**. A marca foge do clichê "cursinho colorido de internet" (azul corporativo, gradientes neon, cards arredondados) e assume estética de **manual de campo e HUD militar**.
- **Atributos-chave:** Autoridade sóbria, contraste extremo, geometria cortada a laser (chanfros 45°), densidade informacional organizada por telemetria numérica (`[ 02 ]`..`[ 14 ]`) e foco absoluto em leitura e conversão.
- **Polaridade Dupla (Dual-Polarity):**
  - **Dark Tactical (SSOT):** Web, landing pages, capas de apostilas, banners de abertura de disciplina e cabeçalhos de tabela.
  - **Paper Tactical:** Derivação oficial de alta legibilidade e economia de toner para miolo de apostilas digitais/impressas (honrando a promessa do site: *"ler na plataforma, baixar e imprimir"*).

---

## 2. Sistema Cromático Dual-Polarity

### 2.1 Dark Tactical (SSOT — Site)

| Token | Valor | Papel Semântico | Contraste vs `#0A0A08` |
|---|---|---|---|
| `--bg` | `#0A0A08` | Obsidian quente — canvas principal | — |
| `--bg-2` | `#0E0E0B` | Bandas alternadas (`.band`) | — |
| `--panel` | `#141410` | Cards, planos e blocos de destaque | — |
| `--panel-2` | `#1A1914` | Estados hover e elevação interna | — |
| `--text` | `#ECE7DC` | Pergaminho claro — títulos e texto primário | **16.07:1** (AAA) |
| `--soft` | `#B9B3A6` | Leads, descrições e listas de apoio | **9.49:1** (AAA) |
| `--muted` | `#8A8477` | Metadados HUD, legendas e notas | **5.33:1** (AA) |
| `--dim` | `#5E594F` | **Somente** telemetria decorativa / rail | **2.85:1** (N/A texto) |
| `--gold` | `#D4AF37` | Ouro tático — destaque, ícones, filetes | **9.42:1** (AAA) |
| `--gold-l` / `--gold-ll` | `#ECD27A` / `#F5E3A1` | Brilho especular do gradiente metálico | — |
| `--gold-d` / `--gold-dd` | `#A8841F` / `#4A3A10` | Sombra metálica e micro-label sobre ouro | — |
| `--red` | `#E5765C` | Alertas urgentes / escassez | **6.68:1** (AA) |
| `--line` / `--line-2` | `rgba(236,231,220,.10 / .16)` | Grades sutis e bordas estruturais | — |

### 2.2 Paper Tactical (Editorial & Impressão)

| Token | Valor | Papel Semântico | Contraste Verificado |
|---|---|---|---|
| `surface` | `#FFFFFF` | Fundo padrão de impressão A4 | — |
| `surfaceWarm` | `#F8F6F1` | Fundo alternativo de leitura em tela (PDF/Tablet) | — |
| `panelTint` | `#F2EFE6` | Caixas `REGRA`, `COMPROMISSO` e faixa de gabarito | — |
| `ink` | `#0A0A08` | Corpo principal, enunciados e títulos H2 | **19.81:1** (`#FFF`) / **18.35:1** (`#F8F6F1`) |
| `inkSoft` | `#2E2C24` | Comentários de gabarito e notas explicativas | **12.95:1** (`#F8F6F1`) |
| `inkMuted` | `#5E594F` | Running headers/footers e metadados | **6.96:1** (`#FFF`) / **6.44:1** (`#F8F6F1`) |
| `goldAccent` | `#D4AF37` | Filetes, barras laterais e fundo de badge com texto `#0A0A08` | **9.42:1** (badge) |
| `goldInk` | `#7A5E0F` | Índices `[ 01 ]`, links legais e destaques em texto claro | **6.11:1** (`#FFF`) / **5.66:1** (`#F8F6F1`) |
| `alertInk` / `alertBg` | `#B53D22` / `#FDF2EF` | Caixa `ATENÇÃO` e alertas normativos | **5.75:1** (`#FFF`) / **5.23:1** (`#FDF2EF`) |

> [!CAUTION]
> **Regras Invioláveis de Cor:**
> 1. **Nunca** usar `#D4AF37` como cor de texto ou borda fina de leitura sobre fundo branco/creme (`2.10:1` — falha WCAG). Usar `goldInk (#7A5E0F)` para texto e restringir `#D4AF37` a barras laterais, filetes e badges com tinta `#0A0A08`.
> 2. **Nunca** usar azul corporativo genérico (`#1E557A`, `#EAF1F5` ou similares) em materiais da marca.

---

## 3. Arquitetura Tipográfica

| Família | Papel | Pesos | Uso & Tratamento | Fallback Word/DOCX |
|---|---|---|---|---|
| **Chakra Petch** | Display / Tático | 500, 600, 700 | Títulos H1/H2, botões, cards de plano, banners. Sempre `uppercase`, `line-height: 0.94–1.05`, tracking `-0.01em` (títulos) ou `+0.08em` (botões). | `Bahnschrift` (ou `Arial Narrow`) |
| **JetBrains Mono** | Telemetria / HUD | 400, 500, 700 | Índices `[ 0N ]`, tags, running headers/footers, datas, gabaritos tabulares. Sempre `uppercase`, tracking `+0.12em` a `+0.24em`. | `Consolas` |
| **Archivo** | Corpo Editorial | 400, 500, 600, 700, 800 | Parágrafos longos, listas, enunciados de questões, leads. `line-height: 1.55–1.65`, sem caixa alta forçada. | `Calibri` (ou `Segoe UI`) |

- **Escala Web:** `H1 clamp(40px, 5.8vw, 88px)` · `Section Title clamp(32px, 4.2vw, 58px)` · `Lead clamp(16px, 1.35vw, 19px)` · `Body 16px` · `HUD 12px` · `Tag 11px`.
- **Escala Editorial A4 (`210×297mm`, margens `20mm / 18mm`):** `Capa 34pt` · `H1 Disciplina 18pt` · `H2 Tópico 12.5pt` · `Corpo 10pt/1.55` · `Tabela 9pt` · `Callout Label 8.5pt` · `HUD Header/Footer 7.5–8pt`.

---

## 4. Gramática Geométrica, Textura e Componentes-Assinatura

1. **Anti-Arredondamento Estrutural:** `border-radius: 0px` em cards, botões, inputs, tabelas e caixas (`50%` apenas em `.dot` de status pulsante; `<= 8px` restrito a molduras de mídia).
2. **Chanfros 45° (`clip-path`):** Corte no canto inferior direito (`7px` a `12px`) em botões `.btn-gold` / `.tac .chev` e corte no canto superior direito (`8px`) em `.tag`.
3. **Cabeçalho HUD (`.hud`):** Padrão obrigatório de abertura de seção: `[ 0N ] CATEGORIA // SUBTÍTULO` seguido por linha de 1px em gradiente dourado (`rgba(212,175,55,.45) -> 0`).
4. **Corner Brackets (`.bk`):** 4 cantoneiras `12×12px` (`1.5px solid #D4AF37`) posicionadas a `-7px` fora do elemento de ação principal; expandem `+3px` no hover.
5. **Botão Tático Tripartido (`.tac`):** Bloco esquerdo com retícula de mira (`#0A0A08` + borda ouro) + corpo em gradiente metálico (`#F5E3A1 -> #D4AF37 -> #A8841F`) com micro-label mono + bloco direito chanfrado (`>>`).
6. **Textura Grain & Rail Vertical:** Ruído SVG (`opacity: .22; mix-blend-mode: overlay`) exclusivo para telas Dark Tactical; **desligado** em `@media print` e Paper Tactical para manter nitidez tipográfica.

---

## 5. Linguagem de Movimento e Interação (Web)

- **Curva padrão:** `--ease: cubic-bezier(.2, .8, .2, 1)`.
- **Micro-interações de assinatura:** `sheen` (varredura de luz no botão `.tac` a cada 4.5s), `blink` (ponto de status ao vivo), `hud.in .ln` (extensão da linha HUD via `scaleX(0 -> 1)`), rotação de `90deg` na mira `.ret svg` no hover e efeitos balísticos dedicados na faixa promocional (`casing`, `flash`, `hole`, `impact`).
- **Acessibilidade:** Respeito obrigatório a `@media (prefers-reduced-motion: reduce)`.

---

## 6. Brasão, Direção Fotográfica e Tom de Voz

- **Análise dos Ativos Visuais:**
  - [logo-96.png](file:///c:/Users/igorc/OneDrive/Desktop/manual-do-mike/logo-96.png) (`96×96px`) e `logo.webp` (`400×400px`) trazem o brasão circular Pitbull em `#000000` + amarelo vivo `#F8C800`/`#FFC800`.
  - `emblema-mike.webp` (`244×244px`) já apresenta a **evolução oficial** do mesmo brasão harmonizado em ouro metálico (`#D4AF37`/`#ECD27A`) sobre preto.
  - `apostila-soldado-pmba.webp` estabelece a linguagem da capa PMBA: fundo escuro rochoso/caatinga com luz dourada ao fundo, operador fardado visto de costas, brasão institucional PMBA no topo, eyebrow `CONTEÚDO COMPLETO`, display `APOSTILA PMBA` branco de alto impacto e barra inferior com contatos + faixa `POLÍCIA MILITAR DA BAHIA`.
- **Regras do Brasão:** Nunca recolorir ou deformar o arquivo original; em peças Dark Tactical, isolar sobre `#0A0A08`/`#000000`; preferir `emblema-mike.webp` (ou vetor oficial) quando o fundo já usar ouro metálico `#D4AF37`.
- **Tom de Voz (Léxico Operacional):** Verbos imperativos e taxonomia tática observados nas 14 seções do site: `TURMAS ABERTAS`, `ARSENAL`, `EQUIPAMENTO`, `MATERIAL DE APOIO`, `BRIEFING`, `EFETIVO`, `REGISTRO`, `RAIO DE ATUAÇÃO`, `INTERROGATÓRIO`, `DECISÃO // SUA VEZ`. Direto, técnico, sem hype vazio.

---

## 7. Blueprint Editorial para Apostilas (Mapeado na `Apostila_Completa_Soldado_PMBA.docx`)

Mapeamento dos **10 componentes estruturais reais** inventariados no `.docx` (762 parágrafos, 5 tabelas, 72 gabaritos):

| # | Componente Real (`.docx`) | Polaridade | Especificação Visual Manual do Mike |
|---|---|---|---|
| 1 | **Capa Dark Ops** (parágrafos iniciais) | Dark Tactical | Fundo `#0A0A08`, topo com brasão + linha HUD, `APOSTILA` / `SOLDADO PMBA` em `Chakra Petch` 34pt, subtítulo `Archivo`, bloco inferior chanfrado com edição e base programática (SAEB nº 05/2022). |
| 2 | **Running Header & Footer** (`header1`/`footer1`) | Paper Tactical | `JetBrains Mono` 7.5–8pt `#5E594F` uppercase (`PMBA • SOLDADO • MATERIAL DE ESTUDO` \| `PAG // 00`) separado por filete `0.5pt rgba(10,10,8,.12)`. |
| 3 | **Sumário Indexado** (`SUMÁRIO`) | Paper Tactical | Lista em grade com índices `[ 01 ]`..`[ 15 ]` em `JetBrains Mono` `#7A5E0F`, títulos em `Archivo 600 #0A0A08` e filete pontilhado até o número da página. |
| 4 | **Abertura de Disciplina** (`19× Heading1`) | Dark Tactical | Faixa full-width `#0A0A08` (chanfro 10px no canto inferior direito), eyebrow `[ 0N ] // DISCIPLINA` em `#D4AF37`, título `Chakra Petch 18pt #ECE7DC` + filete inferior `2pt #D4AF37`. |
| 5 | **Subtópico** (`100× Heading2`) | Paper Tactical | `Chakra Petch 12.5pt 600 #0A0A08`, numeração (`1.1`, `1.2`) em `#7A5E0F`, barra vertical esquerda `3pt #D4AF37` e `keep-with-next` obrigatório. |
| 6 | **Corpo e Listas** (`165 Normal`, `265 ListBullet`, `9 ListNumber`) | Paper Tactical | `Archivo 10pt/1.55 #0A0A08`; bullets com marcador quadrado `■` em `#A8841F`; listas numeradas com algarismo tabular `#7A5E0F`. |
| 7 | **Callouts Táticos** (`3 tabelas 1×1`: `ATENÇÃO`, `REGRA`, `COMPROMISSO`) | Paper Tactical | Fundo `#FDF2EF` + borda `3.5pt #B53D22` para `ATENÇÃO`; fundo `#F2EFE6` + borda `3.5pt #D4AF37` para `REGRA` e `COMPROMISSO`. Tag `JetBrains Mono 8.5pt` em caixa alta. |
| 8 | **Tabelas de Dados** (Prova `4×3` e Plano `8×3`) | Paper Tactical | Cabeçalho `#0A0A08` com texto `#D4AF37` (`Chakra Petch 9pt`), linhas alternadas `#FFFFFF`/`#F8F6F1`, divisórias `rgba(10,10,8,.12)` sem grade vertical pesada. |
| 9 | **Bloco de Questões** (`204× ListBullet2` + `72× Gabarito`) | Paper Tactical | Enunciado em `Archivo 10pt`; alternativas A–D recuadas com letra em `JetBrains Mono 700 #7A5E0F`; Gabarito em faixa `#F2EFE6` com badge `[ GABARITO: X ]` (`#0A0A08`/`#D4AF37`) e comentário em `#2E2C24`. |
| 10 | **Seções Finais** (Redação, Mini-Simulado, Gabarito Geral, Legislação) | Paper Tactical | Gabarito Geral em matriz tabular compacta (`JetBrains Mono`); Legislação com citações normativas destacadas e links em `#7A5E0F`. |

---

## 8. Auditoria Crítica Sênior (Achados, Riscos e Recomendações)

1. **Tensão Cromática Brasão × Site:** `logo-96.png` e `logo.webp` usam amarelo saturado (`#F8C800`), enquanto o site consolidou ouro escovado (`#D4AF37`) e já produziu `emblema-mike.webp` nessa tonalidade. **Ação:** adotar `emblema-mike.webp` (ou pedir o vetor SVG mestre) nas capas e peças em ouro metálico; reservar o amarelo `#F8C800` apenas quando o brasão oficial for aplicado isolado em preto puro.
2. **Alerta Crítico de Resolução (`logo-96.png`):** Com `96×96px`, o arquivo local serve apenas como favicon/avatar web (em A4 a 300 DPI teria ~8mm). **Ação:** obter SVG/PNG ≥ `1200×1200px` antes de fechar arquivo gráfico para impressão.
3. **Gaps WCAG:** `--dim (#5E594F)` sobre `#0A0A08` entrega `2.85:1` (manter restrito a bordas/telemetria decorativa); `#D4AF37` sobre branco entrega `2.10:1` (usar `goldInk #7A5E0F` no miolo Paper Tactical).
4. **Desconexão Crítica na `Apostila_Completa_Soldado_PMBA.docx` Atual:** O `.docx` usa paleta azul genérica (`#1E557A`, `#247A78`, `#EAF1F5`) totalmente incompatível com a marca, além de erro tipográfico na capa (`POLÍCIA MILITARDA BAHIA` sem espaço).
5. **Recomendação de Pipeline Editorial (Alavanca 80/20):** Para a diagramação na próxima etapa, **HTML/CSS + Chromium/WeasyPrint → PDF** entrega 100% de fidelidade a `Chakra Petch`/`JetBrains Mono`/`Archivo`, chanfros `clip-path`, `tokens/tokens.css` e capa Dark Ops; o Word/DOCX nativo não suporta chanfros nem Google Fonts embutidas com confiabilidade multiplataforma e deve ficar apenas como fonte de conteúdo ou saída secundária via fallbacks (`Bahnschrift`/`Consolas`/`Calibri`).
