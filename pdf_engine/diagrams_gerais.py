"""Diagramas vetoriais SVG (Módulos 00 a 06) — Estilo Técnico Anti-IA Manual do Mike."""

from __future__ import annotations

# Paleta editorial SVG (WCAG AA/AAA sobre papel branco #FFFFFF)
INK = "#0A0A08"
INK_SOFT = "#2E2C24"
INK_MUTED = "#5E594F"
PAPER_WARM = "#F8F6F1"
PANEL_TINT = "#F2EFE6"
GOLD = "#D4AF37"
GOLD_D = "#A8841F"
GOLD_INK = "#7A5E0F"
ALERT = "#B53D22"
ALERT_BG = "#FDF2EF"
LINE = "rgba(10,10,8,0.18)"

F_HEAD = "Chakra Petch, sans-serif"
F_SANS = "Archivo, sans-serif"
F_MONO = "JetBrains Mono, monospace"


def _svg_wrap(height: int, body: str) -> str:
    return (
        f'<svg viewBox="0 0 680 {height}" width="100%" xmlns="http://www.w3.org/2000/svg" '
        f'style="display:block;font-family:{F_SANS};">'
        f'<defs>'
        f'<marker id="arr-k" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="6" markerHeight="6" orient="auto">'
        f'<path d="M0,1 L7,4 L0,7 Z" fill="{INK}"/></marker>'
        f'<marker id="arr-g" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="6" markerHeight="6" orient="auto">'
        f'<path d="M0,1 L7,4 L0,7 Z" fill="{GOLD_INK}"/></marker>'
        f'</defs>{body}</svg>'
    )


def svg_raio_x_prova() -> str:
    """Cap 00: Raio-X proporcional da prova (50 Gerais + 30 Específicas + Redação) + Revisão 24h/7d/30d."""
    body = f"""
    <text x="0" y="13" font-family="{F_MONO}" font-size="9" font-weight="700" fill="{GOLD_INK}" letter-spacing="1">DISTRIBUIÇÃO DA PROVA OBJETIVA (80 QUESTÕES · 4H30 · 1,25 PT/QUESTÃO)</text>
    <rect x="0" y="20" width="425" height="26" fill="{INK}"/>
    <text x="10" y="37" font-family="{F_HEAD}" font-size="11" font-weight="700" fill="#ECE7DC">50 CONHECIMENTOS GERAIS (62,5%)</text>
    <rect x="427" y="20" width="253" height="26" fill="{GOLD}"/>
    <text x="437" y="37" font-family="{F_HEAD}" font-size="11" font-weight="700" fill="{INK}">30 ESPECÍFICOS (37,5%)</text>
    <text x="0" y="59" font-size="9.2" fill="{INK_SOFT}">Português · Matemática · História · Geografia · Atualidades · Informática</text>
    <text x="427" y="59" font-size="9.2" fill="{INK_SOFT}">Constitucional · DH · Adm · Penal · Igualdade · CPM</text>

    <line x1="0" y1="70" x2="680" y2="70" stroke="{LINE}" stroke-width="1"/>
    <text x="0" y="85" font-family="{F_MONO}" font-size="9" font-weight="700" fill="{GOLD_INK}" letter-spacing="1">CICLO DE REVISÃO ESPAÇADA E REDAÇÃO</text>
    <rect x="0" y="92" width="145" height="34" fill="{PAPER_WARM}" stroke="{LINE}"/>
    <text x="10" y="106" font-family="{F_MONO}" font-size="8.6" font-weight="700" fill="{GOLD_INK}">T + 24 HORAS</text>
    <text x="10" y="119" font-size="9" fill="{INK}">Releitura ativa + erros</text>
    <line x1="145" y1="109" x2="173" y2="109" stroke="{INK}" stroke-width="1.2" marker-end="url(#arr-k)"/>

    <rect x="176" y="92" width="145" height="34" fill="{PAPER_WARM}" stroke="{LINE}"/>
    <text x="186" y="106" font-family="{F_MONO}" font-size="8.6" font-weight="700" fill="{GOLD_INK}">T + 07 DIAS</text>
    <text x="186" y="119" font-size="9" fill="{INK}">Bateria de questões</text>
    <line x1="321" y1="109" x2="349" y2="109" stroke="{INK}" stroke-width="1.2" marker-end="url(#arr-k)"/>

    <rect x="352" y="92" width="145" height="34" fill="{PAPER_WARM}" stroke="{LINE}"/>
    <text x="362" y="106" font-family="{F_MONO}" font-size="8.6" font-weight="700" fill="{GOLD_INK}">T + 30 DIAS</text>
    <text x="362" y="119" font-size="9" fill="{INK}">Refazer erros e dúvidas</text>

    <rect x="512" y="92" width="168" height="34" fill="{PANEL_TINT}" stroke="{GOLD_D}" stroke-width="1.2"/>
    <text x="522" y="106" font-family="{F_MONO}" font-size="8.6" font-weight="700" fill="{INK}">DISCURSIVA + CORTE</text>
    <text x="522" y="119" font-size="9" fill="{INK_SOFT}">1 de 3 temas · mín. 60 pts</text>
    """
    return _svg_wrap(132, body)


def svg_acentuacao_quadro() -> str:
    """Cap 01 (1.3): Quadro-síntese de acentuação gráfica vigente."""
    body = f"""
    <rect x="0" y="0" width="218" height="24" fill="{INK}"/>
    <text x="10" y="16" font-family="{F_HEAD}" font-size="10.5" font-weight="700" fill="{GOLD}">OXÍTONAS (última tônica)</text>
    <rect x="0" y="24" width="218" height="70" fill="{PAPER_WARM}" stroke="{LINE}"/>
    <text x="10" y="42" font-size="9.8" font-weight="600" fill="{INK}">Terminadas em:</text>
    <text x="10" y="58" font-family="{F_MONO}" font-size="9.5" fill="{GOLD_INK}">a(s) · e(s) · o(s) · em(ens)</text>
    <text x="10" y="76" font-size="9.2" fill="{INK_MUTED}">Ex.: sofá, café, cipó, parabéns</text>

    <rect x="231" y="0" width="218" height="24" fill="{INK}"/>
    <text x="241" y="16" font-family="{F_HEAD}" font-size="10.5" font-weight="700" fill="{GOLD}">PAROXÍTONAS (penúltima)</text>
    <rect x="231" y="24" width="218" height="70" fill="{PAPER_WARM}" stroke="{LINE}"/>
    <text x="241" y="42" font-size="9.8" font-weight="600" fill="{INK}">Regra inversa às oxítonas:</text>
    <text x="241" y="58" font-family="{F_MONO}" font-size="9" fill="{GOLD_INK}">l, n, r, x, ps, ã(s), ão(s), i(s), us</text>
    <text x="241" y="76" font-size="9.2" fill="{INK_MUTED}">Ex.: caráter, tórax, órgão, júri</text>

    <rect x="462" y="0" width="218" height="24" fill="{INK}"/>
    <text x="472" y="16" font-family="{F_HEAD}" font-size="10.5" font-weight="700" fill="{GOLD}">PROPAROXÍTONAS</text>
    <rect x="462" y="24" width="218" height="70" fill="{PAPER_WARM}" stroke="{LINE}"/>
    <text x="472" y="44" font-size="10" font-weight="700" fill="{INK}">TODAS são acentuadas</text>
    <text x="472" y="60" font-family="{F_MONO}" font-size="9" fill="{GOLD_INK}">Sem exceção na norma vigente</text>
    <text x="472" y="76" font-size="9.2" fill="{INK_MUTED}">Ex.: código, pública, jurídico</text>

    <rect x="0" y="104" width="680" height="32" fill="{PANEL_TINT}" stroke="{GOLD_D}" stroke-width="1"/>
    <text x="10" y="124" font-family="{F_MONO}" font-size="8.8" font-weight="700" fill="{INK}">NOVO ACORDO:</text>
    <text x="96" y="124" font-size="9.5" fill="{INK_SOFT}">Ditongos abertos éi/ói perdem acento em paroxítonas (ideia, assembleia); permanecem em oxítonas (herói, papéis).</text>
    """
    return _svg_wrap(142, body)


def svg_fluxograma_crase() -> str:
    """Cap 01 (1.5): Fluxograma de decisão da crase."""
    body = f"""
    <rect x="0" y="22" width="150" height="58" fill="{INK}"/>
    <text x="12" y="42" font-family="{F_MONO}" font-size="8.5" fill="{GOLD}">PASSO 01</text>
    <text x="12" y="57" font-size="10" font-weight="600" fill="#ECE7DC">Termo regente exige</text>
    <text x="12" y="70" font-size="10" font-weight="600" fill="#ECE7DC">preposição "a"?</text>
    <line x1="150" y1="51" x2="178" y2="51" stroke="{INK}" stroke-width="1.3" marker-end="url(#arr-k)"/>

    <rect x="181" y="22" width="160" height="58" fill="{PAPER_WARM}" stroke="{INK}" stroke-width="1.2"/>
    <text x="193" y="42" font-family="{F_MONO}" font-size="8.5" fill="{GOLD_INK}">TESTE PRÁTICO</text>
    <text x="193" y="57" font-size="9.8" font-weight="600" fill="{INK}">Troque por masculino:</text>
    <text x="193" y="70" font-size="9.8" fill="{INK_SOFT}">Se surgir "ao" → há crase</text>

    <line x1="341" y1="35" x2="395" y2="18" stroke="{INK}" stroke-width="1.2" marker-end="url(#arr-k)"/>
    <line x1="341" y1="51" x2="395" y2="51" stroke="{GOLD_INK}" stroke-width="1.2" marker-end="url(#arr-g)"/>
    <line x1="341" y1="67" x2="395" y2="85" stroke="{ALERT}" stroke-width="1.2"/>

    <rect x="398" y="0" width="282" height="32" fill="{PANEL_TINT}" stroke="{GOLD_D}" stroke-width="1.2"/>
    <text x="408" y="14" font-family="{F_MONO}" font-size="8.2" font-weight="700" fill="{GOLD_INK}">OBRIGATÓRIA</text>
    <text x="408" y="26" font-size="9" fill="{INK}">Horas (às 8h), locuções fem. (à noite, às pressas)</text>

    <rect x="398" y="36" width="282" height="32" fill="{PAPER_WARM}" stroke="{LINE}"/>
    <text x="408" y="50" font-family="{F_MONO}" font-size="8.2" font-weight="700" fill="{INK}">FACULTATIVA</text>
    <text x="408" y="62" font-size="9" fill="{INK_SOFT}">Antes de nome próprio fem. ou possessivo fem.</text>

    <rect x="398" y="72" width="282" height="32" fill="{ALERT_BG}" stroke="{ALERT}" stroke-width="1.2"/>
    <text x="408" y="86" font-family="{F_MONO}" font-size="8.2" font-weight="700" fill="{ALERT}">PROIBIDA</text>
    <text x="408" y="98" font-size="9" fill="{INK}">Antes de verbo, masculino, pron. pessoal, cara a cara</text>
    """
    return _svg_wrap(110, body)


def svg_matematica_funcoes_geo() -> str:
    """Cap 02 (2.5 & 2.8): Parábola quadrática + Triângulo retângulo trigonométrico."""
    body = f"""
    <!-- Painel Esquerdo: Função Quadrática -->
    <rect x="0" y="0" width="328" height="170" fill="{PAPER_WARM}" stroke="{LINE}"/>
    <text x="12" y="18" font-family="{F_MONO}" font-size="8.8" font-weight="700" fill="{GOLD_INK}">FUNÇÃO QUADRÁTICA: f(x) = ax² + bx + c</text>
    <line x1="25" y1="108" x2="155" y2="108" stroke="{INK_MUTED}" stroke-width="1"/>
    <line x1="90" y1="32" x2="90" y2="146" stroke="{INK_MUTED}" stroke-width="1"/>
    <path d="M 42,42 Q 90,152 138,42" fill="none" stroke="{INK}" stroke-width="2"/>
    <circle cx="90" cy="97" r="3" fill="{GOLD_INK}"/>
    <text x="64" y="160" font-family="{F_MONO}" font-size="8.5" font-weight="700" fill="{INK}">a &gt; 0 (mínimo)</text>

    <line x1="175" y1="108" x2="305" y2="108" stroke="{INK_MUTED}" stroke-width="1"/>
    <line x1="240" y1="32" x2="240" y2="146" stroke="{INK_MUTED}" stroke-width="1"/>
    <path d="M 192,135 Q 240,25 288,135" fill="none" stroke="{GOLD_INK}" stroke-width="2"/>
    <circle cx="240" cy="80" r="3" fill="{INK}"/>
    <text x="212" y="160" font-family="{F_MONO}" font-size="8.5" font-weight="700" fill="{GOLD_INK}">a &lt; 0 (máximo)</text>
    <text x="118" y="34" font-family="{F_MONO}" font-size="8.2" fill="{INK_MUTED}">Vértice: xv = -b/2a · yv = -Δ/4a</text>

    <!-- Painel Direito: Triângulo Retângulo -->
    <rect x="348" y="0" width="332" height="170" fill="{PAPER_WARM}" stroke="{LINE}"/>
    <text x="360" y="18" font-family="{F_MONO}" font-size="8.8" font-weight="700" fill="{GOLD_INK}">TRIGONOMETRIA NO TRIÂNGULO RETÂNGULO</text>
    <polygon points="382,132 518,132 382,48" fill="#FFFFFF" stroke="{INK}" stroke-width="2"/>
    <rect x="382" y="120" width="12" height="12" fill="none" stroke="{GOLD_INK}" stroke-width="1.2"/>
    <text x="362" y="95" font-size="8.5" font-weight="600" fill="{INK}" transform="rotate(-90 362 95)">Oposto</text>
    <text x="418" y="146" font-size="9" font-weight="600" fill="{INK}">Cateto Adjacente</text>
    <text x="456" y="84" font-size="9" font-weight="700" fill="{GOLD_INK}">Hipotenusa</text>
    <text x="492" y="126" font-family="{F_MONO}" font-size="9" font-weight="700" fill="{INK}">θ</text>

    <rect x="536" y="38" width="132" height="114" fill="#FFFFFF" stroke="{LINE}"/>
    <text x="545" y="56" font-family="{F_MONO}" font-size="8.5" font-weight="700" fill="{INK}">sen θ = op / hip</text>
    <text x="545" y="76" font-family="{F_MONO}" font-size="8.5" font-weight="700" fill="{INK}">cos θ = adj / hip</text>
    <text x="545" y="96" font-family="{F_MONO}" font-size="8.5" font-weight="700" fill="{INK}">tg θ  = op / adj</text>
    <line x1="545" y1="108" x2="658" y2="108" stroke="{LINE}"/>
    <text x="545" y="124" font-family="{F_MONO}" font-size="8.2" font-weight="700" fill="{GOLD_INK}">Pitágoras:</text>
    <text x="545" y="139" font-family="{F_MONO}" font-size="8.5" fill="{INK}">h² = c₁² + c₂²</text>
    """
    return _svg_wrap(176, body)


def svg_combinatoria_decisao() -> str:
    """Cap 02 (2.7): Árvore de decisão de Análise Combinatória."""
    body = f"""
    <rect x="0" y="24" width="165" height="50" fill="{INK}"/>
    <text x="12" y="44" font-family="{F_MONO}" font-size="8.2" fill="{GOLD}">PERGUNTA 01</text>
    <text x="12" y="60" font-size="10" font-weight="600" fill="#ECE7DC">Usa TODOS os n elementos?</text>
    <line x1="165" y1="38" x2="215" y2="20" stroke="{INK}" stroke-width="1.2" marker-end="url(#arr-k)"/>
    <line x1="165" y1="58" x2="215" y2="74" stroke="{INK}" stroke-width="1.2" marker-end="url(#arr-k)"/>
    <text x="174" y="24" font-family="{F_MONO}" font-size="8" font-weight="700" fill="{GOLD_INK}">SIM</text>
    <text x="174" y="79" font-family="{F_MONO}" font-size="8" font-weight="700" fill="{INK}">NÃO</text>

    <rect x="218" y="0" width="462" height="36" fill="{PANEL_TINT}" stroke="{GOLD_D}"/>
    <text x="230" y="22" font-family="{F_HEAD}" font-size="11" font-weight="700" fill="{INK}">PERMUTAÇÃO SIMPLES:  P(n) = n!</text>
    <text x="480" y="22" font-size="9.5" fill="{INK_MUTED}">Ex.: anagramas e filas completas</text>

    <rect x="218" y="50" width="168" height="48" fill="{PAPER_WARM}" stroke="{INK}" stroke-width="1.2"/>
    <text x="230" y="68" font-family="{F_MONO}" font-size="8.2" fill="{GOLD_INK}">PERGUNTA 02 (p &lt; n)</text>
    <text x="230" y="84" font-size="10" font-weight="600" fill="{INK}">A ordem importa?</text>
    <line x1="386" y1="62" x2="430" y2="52" stroke="{INK}" stroke-width="1.2" marker-end="url(#arr-k)"/>
    <line x1="386" y1="84" x2="430" y2="94" stroke="{GOLD_INK}" stroke-width="1.2" marker-end="url(#arr-g)"/>

    <rect x="433" y="40" width="247" height="30" fill="#FFFFFF" stroke="{INK}"/>
    <text x="443" y="59" font-family="{F_MONO}" font-size="8.8" font-weight="700" fill="{INK}">SIM → ARRANJO: A(n,p) = n! / (n-p)!</text>

    <rect x="433" y="76" width="247" height="30" fill="{PAPER_WARM}" stroke="{GOLD_D}"/>
    <text x="443" y="95" font-family="{F_MONO}" font-size="8.5" font-weight="700" fill="{GOLD_INK}">NÃO → COMBINAÇÃO: C(n,p) = n! / [p!(n-p)!]</text>
    """
    return _svg_wrap(112, body)


def svg_linha_tempo_brasil() -> str:
    """Cap 03 (3.3): Linha do tempo Brasil Colônia -> Nova República."""
    milestones = [
        ("1500", "Descobrimento", "Colônia"),
        ("1549", "Gov.-Geral", "Salvador"),
        ("1808", "Corte / Portos", "Joanino"),
        ("1822", "Independência", "1º Reinado"),
        ("1888", "Lei Áurea", "Abolição"),
        ("1889", "República", "1ª Rep."),
        ("1930", "Era Vargas", "Trab./Est.Novo"),
        ("1964", "Regime Militar", "AI-5 (1968)"),
        ("1988", "CF Cidadã", "Nova Rep."),
    ]
    parts = [f'<line x1="20" y1="48" x2="660" y2="48" stroke="{INK}" stroke-width="2"/>']
    for i, (yr, lbl, sub) in enumerate(milestones):
        x = 34 + i * 76
        is_alt = i % 2 == 1
        col = GOLD_INK if yr in ("1549", "1822", "1988") else INK
        parts.append(f'<rect x="{x-4}" y="44" width="8" height="8" fill="{GOLD if yr in ("1549","1822","1988") else INK}"/>')
        parts.append(f'<text x="{x}" y="{24 if not is_alt else 72}" text-anchor="middle" font-family="{F_MONO}" font-size="9.5" font-weight="700" fill="{col}">{yr}</text>')
        parts.append(f'<text x="{x}" y="{36 if not is_alt else 85}" text-anchor="middle" font-size="8.6" font-weight="600" fill="{INK}">{lbl}</text>')
        parts.append(f'<text x="{x}" y="{11 if not is_alt else 97}" text-anchor="middle" font-size="7.8" fill="{INK_MUTED}">{sub}</text>')
    return _svg_wrap(106, "".join(parts))


def svg_revoltas_bahia() -> str:
    """Cap 03 (3.4): Quadro comparativo dos 5 marcos e revoltas da Bahia."""
    rows = [
        ("1798", "Conjuração Baiana (Alfaiates)", "Soldados, artesãos, negros livres/escravizados · Pauta popular e republicana"),
        ("1823", "Independência da Bahia (2 de Julho)", "Entrada das forças brasileiras em Salvador · Consolidação da independência"),
        ("1835", "Revolta dos Malês", "Africanos muçulmanos (nagôs) em Salvador · Resistência à escravidão"),
        ("1837–38", "Sabinada", "Setores médios e militares em Salvador · República baiana provisória"),
        ("1896–97", "Guerra de Canudos", "Antônio Conselheiro no sertão · Pobreza, religiosidade e repressão militar"),
    ]
    parts = [
        f'<rect x="0" y="0" width="680" height="22" fill="{INK}"/>',
        f'<text x="10" y="15" font-family="{F_MONO}" font-size="8.5" font-weight="700" fill="{GOLD}">ANO</text>',
        f'<text x="82" y="15" font-family="{F_MONO}" font-size="8.5" font-weight="700" fill="{GOLD}">MARCO / MOVIMENTO</text>',
        f'<text x="310" y="15" font-family="{F_MONO}" font-size="8.5" font-weight="700" fill="{GOLD}">ATORES E NATUREZA</text>',
    ]
    for i, (yr, title, desc) in enumerate(rows):
        y = 22 + i * 26
        bg = PAPER_WARM if i % 2 == 0 else "#FFFFFF"
        parts.append(f'<rect x="0" y="{y}" width="680" height="26" fill="{bg}" stroke="{LINE}" stroke-width="0.6"/>')
        parts.append(f'<text x="10" y="{y+17}" font-family="{F_MONO}" font-size="9" font-weight="700" fill="{GOLD_INK}">{yr}</text>')
        parts.append(f'<text x="82" y="{y+17}" font-size="9.3" font-weight="700" fill="{INK}">{title}</text>')
        parts.append(f'<text x="310" y="{y+17}" font-size="8.8" fill="{INK_SOFT}">{desc}</text>')
    return _svg_wrap(156, "".join(parts))


def svg_relevo_e_energia() -> str:
    """Cap 04 (4.1 & 4.3): Perfil de relevo + Matriz Energética vs Matriz Elétrica."""
    body = f"""
    <!-- Esquerda: Perfil Geomorfológico -->
    <rect x="0" y="0" width="350" height="145" fill="{PAPER_WARM}" stroke="{LINE}"/>
    <text x="12" y="18" font-family="{F_MONO}" font-size="8.8" font-weight="700" fill="{GOLD_INK}">CLASSIFICAÇÃO DO RELEVO (PROCESSOS)</text>
    <path d="M 15,92 L 15,48 L 118,48 L 148,104 L 235,104 L 258,86 L 335,86 L 335,126 L 15,126 Z" fill="{PANEL_TINT}" stroke="{INK}" stroke-width="1.5"/>
    <text x="30" y="42" font-family="{F_HEAD}" font-size="10" font-weight="700" fill="{INK}">PLANALTO</text>
    <text x="30" y="66" font-size="8.5" fill="{GOLD_INK}">Predomina erosão</text>
    <text x="150" y="96" font-family="{F_HEAD}" font-size="10" font-weight="700" fill="{INK}">DEPRESSÃO</text>
    <text x="150" y="118" font-size="8.5" fill="{INK_MUTED}">Rebaixada ao entorno</text>
    <text x="262" y="78" font-family="{F_HEAD}" font-size="10" font-weight="700" fill="{INK}">PLANÍCIE</text>
    <text x="255" y="102" font-size="8.5" fill="{GOLD_INK}">Deposição</text>

    <!-- Direita: Matriz Energética vs Elétrica -->
    <rect x="366" y="0" width="314" height="145" fill="{PAPER_WARM}" stroke="{LINE}"/>
    <text x="378" y="18" font-family="{F_MONO}" font-size="8.8" font-weight="700" fill="{GOLD_INK}">MATRIZ ENERGÉTICA × MATRIZ ELÉTRICA</text>
    <rect x="380" y="30" width="286" height="102" fill="#FFFFFF" stroke="{INK}" stroke-width="1.4"/>
    <text x="392" y="48" font-family="{F_HEAD}" font-size="10.5" font-weight="700" fill="{INK}">MATRIZ ENERGÉTICA (CONJUNTO TOTAL)</text>
    <text x="392" y="62" font-size="8.8" fill="{INK_MUTED}">Combustíveis, transportes, indústria, calor + luz</text>
    <rect x="392" y="72" width="262" height="48" fill="{PANEL_TINT}" stroke="{GOLD_D}" stroke-width="1.5"/>
    <text x="404" y="91" font-family="{F_HEAD}" font-size="10.5" font-weight="700" fill="{GOLD_INK}">MATRIZ ELÉTRICA (SUBCONJUNTO)</text>
    <text x="404" y="107" font-size="8.8" fill="{INK}">Apenas fontes p/ geração de eletricidade</text>
    """
    return _svg_wrap(150, body)


def svg_globalizacao_desinfo() -> str:
    """Cap 05 (5.1 & 5.3): 4 Dimensões da Globalização + Protocolo Anti-Desinformação."""
    dims = [
        ("ECONÔMICA", "Comércio e cadeias globais"),
        ("POLÍTICA", "Organismos e acordos"),
        ("CULTURAL", "Circulação de hábitos"),
        ("TECNOLÓGICA", "Redes e fluxo de dados"),
    ]
    parts = [f'<text x="0" y="14" font-family="{F_MONO}" font-size="8.8" font-weight="700" fill="{GOLD_INK}">QUATRO DIMENSÕES DA GLOBALIZAÇÃO (EFEITOS DESIGUAIS)</text>']
    for i, (d, s) in enumerate(dims):
        x = i * 172
        parts.append(f'<rect x="{x}" y="22" width="164" height="44" fill="{PAPER_WARM}" stroke="{LINE}"/>')
        parts.append(f'<rect x="{x}" y="22" width="3" height="44" fill="{GOLD}"/>')
        parts.append(f'<text x="{x+10}" y="38" font-family="{F_HEAD}" font-size="9.8" font-weight="700" fill="{INK}">{d}</text>')
        parts.append(f'<text x="{x+10}" y="54" font-size="8.4" fill="{INK_SOFT}">{s}</text>')

    steps = ["01 Autoria", "02 Data", "03 Fonte Primária", "04 Evidências", "05 Confirmação"]
    parts.append(f'<text x="0" y="88" font-family="{F_MONO}" font-size="8.8" font-weight="700" fill="{INK}">PROTOCOLO DE CHECAGEM ANTI-DESINFORMAÇÃO</text>')
    for i, st in enumerate(steps):
        x = i * 138
        parts.append(f'<rect x="{x}" y="96" width="128" height="28" fill="{INK if i==0 else PANEL_TINT}" stroke="{GOLD_D}"/>')
        parts.append(f'<text x="{x+64}" y="114" text-anchor="middle" font-family="{F_MONO}" font-size="8.5" font-weight="700" fill="{GOLD if i==0 else INK}">{st}</text>')
    return _svg_wrap(130, "".join(parts))


def svg_informatica_redes_nuvem() -> str:
    """Cap 06 (6.2, 6.6, 6.7): Escopo de Redes + Pilha Nuvem IaaS/PaaS/SaaS + Atalhos."""
    body = f"""
    <!-- Esquerda: Internet / Extranet / Intranet -->
    <rect x="0" y="0" width="225" height="122" fill="{PAPER_WARM}" stroke="{LINE}"/>
    <text x="10" y="16" font-family="{F_MONO}" font-size="8.5" font-weight="700" fill="{GOLD_INK}">ESCOPO DE REDES</text>
    <rect x="12" y="24" width="201" height="88" fill="#FFFFFF" stroke="{INK}" stroke-width="1.2"/>
    <text x="20" y="38" font-family="{F_MONO}" font-size="8.5" font-weight="700" fill="{INK}">INTERNET (rede pública mundial)</text>
    <rect x="22" y="45" width="181" height="60" fill="{PAPER_WARM}" stroke="{GOLD_D}"/>
    <text x="30" y="59" font-family="{F_MONO}" font-size="8.2" font-weight="700" fill="{GOLD_INK}">EXTRANET (parceiros externos)</text>
    <rect x="32" y="66" width="161" height="32" fill="{INK}"/>
    <text x="112" y="86" text-anchor="middle" font-family="{F_MONO}" font-size="8.5" font-weight="700" fill="{GOLD}">INTRANET (privada)</text>

    <!-- Centro: Pilha Nuvem -->
    <rect x="237" y="0" width="218" height="122" fill="{PAPER_WARM}" stroke="{LINE}"/>
    <text x="247" y="16" font-family="{F_MONO}" font-size="8.5" font-weight="700" fill="{GOLD_INK}">MODELOS DE NUVEM</text>
    <rect x="247" y="24" width="198" height="26" fill="{INK}"/>
    <text x="256" y="41" font-family="{F_MONO}" font-size="8.8" font-weight="700" fill="{GOLD}">SaaS</text>
    <text x="298" y="41" font-size="8.8" fill="#ECE7DC">Software pronto (usuário)</text>
    <rect x="247" y="54" width="198" height="26" fill="{PANEL_TINT}" stroke="{GOLD_D}"/>
    <text x="256" y="71" font-family="{F_MONO}" font-size="8.8" font-weight="700" fill="{GOLD_INK}">PaaS</text>
    <text x="298" y="71" font-size="8.8" fill="{INK}">Plataforma (dev/deploy)</text>
    <rect x="247" y="84" width="198" height="28" fill="#FFFFFF" stroke="{INK}"/>
    <text x="256" y="102" font-family="{F_MONO}" font-size="8.8" font-weight="700" fill="{INK}">IaaS</text>
    <text x="298" y="102" font-size="8.8" fill="{INK_SOFT}">Infraestrutura (rede/VM)</text>

    <!-- Direita: Atalhos Essenciais -->
    <rect x="467" y="0" width="213" height="122" fill="{PAPER_WARM}" stroke="{LINE}"/>
    <text x="477" y="16" font-family="{F_MONO}" font-size="8.5" font-weight="700" fill="{GOLD_INK}">ATALHOS COBRADOS</text>
    <text x="477" y="38" font-family="{F_MONO}" font-size="8.5" font-weight="700" fill="{INK}">Ctrl+C / X / V</text>
    <text x="572" y="38" font-size="8.5" fill="{INK_SOFT}">Copiar/Rec./Colar</text>
    <text x="477" y="57" font-family="{F_MONO}" font-size="8.5" font-weight="700" fill="{INK}">Ctrl+Z / Ctrl+S</text>
    <text x="572" y="57" font-size="8.5" fill="{INK_SOFT}">Desfazer / Salvar</text>
    <text x="477" y="76" font-family="{F_MONO}" font-size="8.5" font-weight="700" fill="{INK}">Alt+Tab</text>
    <text x="572" y="76" font-size="8.5" fill="{INK_SOFT}">Alternar janelas</text>
    <text x="477" y="95" font-family="{F_MONO}" font-size="8.5" font-weight="700" fill="{INK}">Win+E / Win+L</text>
    <text x="572" y="95" font-size="8.5" fill="{INK_SOFT}">Pastas / Bloquear</text>
    <text x="477" y="113" font-family="{F_MONO}" font-size="8" fill="{ALERT}">HTTPS ≠ site honesto (só TLS)</text>
    """
    return _svg_wrap(128, body)
