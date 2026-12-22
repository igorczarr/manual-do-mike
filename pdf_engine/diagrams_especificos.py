"""Diagramas vetoriais SVG (Módulos 07 a 14) — Estilo Técnico Anti-IA Manual do Mike."""

from __future__ import annotations

from .diagrams_gerais import (
    ALERT,
    ALERT_BG,
    F_HEAD,
    F_MONO,
    F_SANS,
    GOLD,
    GOLD_D,
    GOLD_INK,
    INK,
    INK_MUTED,
    INK_SOFT,
    LINE,
    PANEL_TINT,
    PAPER_WARM,
    _svg_wrap,
)


def svg_remedios_domicilio() -> str:
    """Cap 07 (7.2): 5 Remédios Constitucionais + Fluxo de Inviolabilidade Domiciliar."""
    remedies = [
        ("HC", "Habeas Corpus", "Liberdade de locomoção"),
        ("MS", "Mandado de Segurança", "Direito líquido e certo"),
        ("MI", "Mandado de Injunção", "Omissão de norma legal"),
        ("HD", "Habeas Data", "Acesso/retif. de dados"),
        ("AP", "Ação Popular", "Anular ato lesivo público"),
    ]
    parts = [f'<text x="0" y="14" font-family="{F_MONO}" font-size="8.8" font-weight="700" fill="{GOLD_INK}">REMÉDIOS CONSTITUCIONAIS (CF, ART. 5º)</text>']
    for i, (sig, name, desc) in enumerate(remedies):
        x = i * 137
        parts.append(f'<rect x="{x}" y="22" width="131" height="54" fill="{PAPER_WARM}" stroke="{LINE}"/>')
        parts.append(f'<rect x="{x}" y="22" width="28" height="16" fill="{INK}"/>')
        parts.append(f'<text x="{x+14}" y="33" text-anchor="middle" font-family="{F_MONO}" font-size="8.5" font-weight="700" fill="{GOLD}">{sig}</text>')
        parts.append(f'<text x="{x+6}" y="50" font-size="8.4" font-weight="700" fill="{INK}">{name}</text>')
        parts.append(f'<text x="{x+6}" y="66" font-size="7.8" fill="{INK_MUTED}">{desc}</text>')

    parts.append(f'<text x="0" y="96" font-family="{F_MONO}" font-size="8.8" font-weight="700" fill="{INK}">INVIOLABILIDADE DOMICILIAR — QUANDO PODE ENTRAR SEM CONSENTIMENTO?</text>')
    parts.append(f'<rect x="0" y="104" width="332" height="36" fill="{PANEL_TINT}" stroke="{GOLD_D}"/>')
    parts.append(f'<text x="10" y="119" font-family="{F_MONO}" font-size="8.5" font-weight="700" fill="{GOLD_INK}">DIA OU NOITE (A QUALQUER HORA)</text>')
    parts.append(f'<text x="10" y="132" font-size="9.2" fill="{INK}">Flagrante delito · Desastre · Prestar socorro</text>')

    parts.append(f'<rect x="346" y="104" width="334" height="36" fill="{ALERT_BG}" stroke="{ALERT}"/>')
    parts.append(f'<text x="356" y="119" font-family="{F_MONO}" font-size="8.5" font-weight="700" fill="{ALERT}">SOMENTE DURANTE O DIA</text>')
    parts.append(f'<text x="356" y="132" font-size="9.2" fill="{INK}">Por determinação judicial (ordem escrita)</text>')
    return _svg_wrap(146, "".join(parts))


def svg_seguranca_art144() -> str:
    """Cap 07 (7.4 & 7.5): Princípios LIMPE + Papel Constitucional da PMBA vs PC (Art. 144)."""
    body = f"""
    <rect x="0" y="0" width="680" height="30" fill="{INK}"/>
    <text x="12" y="19" font-family="{F_MONO}" font-size="8.8" font-weight="700" fill="{GOLD}">ART. 37 (LIMPE):</text>
    <text x="128" y="19" font-size="9.5" fill="#ECE7DC">Legalidade  ·  Impessoalidade  ·  Moralidade  ·  Publicidade  ·  Eficiência</text>

    <rect x="0" y="40" width="332" height="82" fill="{PANEL_TINT}" stroke="{GOLD_D}" stroke-width="1.3"/>
    <text x="12" y="58" font-family="{F_HEAD}" font-size="11" font-weight="700" fill="{INK}">POLÍCIA MILITAR (PMBA) — ART. 144, §5º</text>
    <text x="12" y="75" font-size="9.2" fill="{INK_SOFT}">• Polícia ostensiva e preservação da ordem pública</text>
    <text x="12" y="90" font-size="9.2" fill="{INK_SOFT}">• Força auxiliar e reserva do Exército (Art. 144, §6º)</text>
    <text x="12" y="105" font-size="9.2" fill="{GOLD_INK}" font-weight="600">• Subordinada ao Governador · Hierarquia e Disciplina</text>

    <rect x="348" y="40" width="332" height="82" fill="{PAPER_WARM}" stroke="{LINE}"/>
    <text x="360" y="58" font-family="{F_HEAD}" font-size="11" font-weight="700" fill="{INK}">POLÍCIA CIVIL (PC) — ART. 144, §4º</text>
    <text x="360" y="75" font-size="9.2" fill="{INK_SOFT}">• Polícia judiciária e apuração de infrações penais</text>
    <text x="360" y="90" font-size="9.2" fill="{INK_SOFT}">• Ressalvada a competência da União</text>
    <text x="360" y="105" font-size="9.2" fill="{INK_MUTED}">• Exceto infrações penais militares</text>
    """
    return _svg_wrap(128, body)


def svg_dh_tratados_forca() -> str:
    """Cap 08 (8.1–8.5): Linha histórica de Direitos Humanos + Escala de Uso da Força."""
    body = f"""
    <!-- Esquerda: Marcos Internacionais -->
    <rect x="0" y="0" width="328" height="126" fill="{PAPER_WARM}" stroke="{LINE}"/>
    <text x="12" y="18" font-family="{F_MONO}" font-size="8.5" font-weight="700" fill="{GOLD_INK}">SISTEMA INTERNACIONAL DE PROTEÇÃO</text>
    <text x="12" y="40" font-family="{F_MONO}" font-size="9" font-weight="700" fill="{INK}">1948</text>
    <text x="54" y="40" font-size="9" fill="{INK_SOFT}">DUDH (ONU — Declaração universal)</text>
    <text x="12" y="62" font-family="{F_MONO}" font-size="9" font-weight="700" fill="{INK}">1966</text>
    <text x="54" y="62" font-size="9" fill="{INK_SOFT}">PIDESC (sociais) &amp; PIDCP (civis/políticos)</text>
    <text x="12" y="84" font-family="{F_MONO}" font-size="9" font-weight="700" fill="{GOLD_INK}">1969</text>
    <text x="54" y="84" font-size="9" fill="{INK}">Pacto de San José (Sistema Interamericano)</text>
    <text x="12" y="106" font-family="{F_MONO}" font-size="9" font-weight="700" fill="{INK}">1995</text>
    <text x="54" y="106" font-size="9" fill="{INK_SOFT}">Declaração de Pequim (Direitos da Mulher)</text>

    <!-- Direita: Escala de Uso da Força -->
    <rect x="344" y="0" width="336" height="126" fill="{PAPER_WARM}" stroke="{LINE}"/>
    <text x="356" y="18" font-family="{F_MONO}" font-size="8.5" font-weight="700" fill="{GOLD_INK}">USO PROPORCIONAL E ESCALONADO DA FORÇA</text>
    <rect x="356" y="28" width="312" height="20" fill="#FFFFFF" stroke="{LINE}"/>
    <text x="364" y="42" font-size="8.8" fill="{INK}">01  Prioridade absoluta a meios não violentos</text>
    <rect x="356" y="51" width="312" height="20" fill="{PANEL_TINT}" stroke="{LINE}"/>
    <text x="364" y="65" font-size="8.8" fill="{INK}">02  Legalidade · Necessidade · Precaução</text>
    <rect x="356" y="74" width="312" height="20" fill="{PANEL_TINT}" stroke="{GOLD_D}"/>
    <text x="364" y="88" font-size="8.8" fill="{INK}">03  Proporcionalidade e prestação de contas</text>
    <rect x="356" y="97" width="312" height="22" fill="{ALERT_BG}" stroke="{ALERT}"/>
    <text x="364" y="112" font-size="8.6" font-weight="700" fill="{ALERT}">04  Força letal: último recurso vs risco iminente de morte</text>
    """
    return _svg_wrap(132, body)


def svg_poderes_atos_adm() -> str:
    """Cap 09 (9.2, 9.3, 9.4): Poderes/Abuso + Extinção dos Atos + Organização."""
    body = f"""
    <!-- Bloco 1: Abuso de Poder -->
    <rect x="0" y="0" width="214" height="114" fill="{PAPER_WARM}" stroke="{LINE}"/>
    <text x="10" y="18" font-family="{F_MONO}" font-size="8.3" font-weight="700" fill="{GOLD_INK}">ABUSO DE PODER</text>
    <rect x="10" y="28" width="194" height="36" fill="{ALERT_BG}" stroke="{ALERT}"/>
    <text x="18" y="43" font-size="9" font-weight="700" fill="{ALERT}">Excesso de Poder</text>
    <text x="18" y="56" font-size="8.3" fill="{INK}">Agente excede competência</text>
    <rect x="10" y="70" width="194" height="36" fill="{ALERT_BG}" stroke="{ALERT}"/>
    <text x="18" y="85" font-size="9" font-weight="700" fill="{ALERT}">Desvio de Finalidade</text>
    <text x="18" y="98" font-size="8.3" fill="{INK}">Ato visa fim diverso da lei</text>

    <!-- Bloco 2: Anulação vs Revogação vs Convalidação -->
    <rect x="226" y="0" width="238" height="114" fill="{PAPER_WARM}" stroke="{LINE}"/>
    <text x="236" y="18" font-family="{F_MONO}" font-size="8.3" font-weight="700" fill="{GOLD_INK}">DESFAZIMENTO DE ATOS</text>
    <text x="236" y="40" font-size="9.2" font-weight="700" fill="{INK}">Anulação:</text>
    <text x="292" y="40" font-size="8.6" fill="{INK_SOFT}">ato ilegal (Adm. ou Jud.)</text>
    <line x1="236" y1="50" x2="452" y2="50" stroke="{LINE}"/>
    <text x="236" y="67" font-size="9.2" font-weight="700" fill="{GOLD_INK}">Revogação:</text>
    <text x="302" y="67" font-size="8.6" fill="{INK_SOFT}">válido / mérito (só Adm.)</text>
    <line x1="236" y1="77" x2="452" y2="77" stroke="{LINE}"/>
    <text x="236" y="94" font-size="9.2" font-weight="700" fill="{INK}">Convalidação:</text>
    <text x="312" y="94" font-size="8.6" fill="{INK_SOFT}">corrige vício sanável</text>

    <!-- Bloco 3: Desconcentração vs Descentralização -->
    <rect x="476" y="0" width="204" height="114" fill="{PAPER_WARM}" stroke="{LINE}"/>
    <text x="486" y="18" font-family="{F_MONO}" font-size="8.3" font-weight="700" fill="{GOLD_INK}">ESTRUTURA ADMINISTRATIVA</text>
    <rect x="486" y="28" width="184" height="36" fill="{PANEL_TINT}" stroke="{GOLD_D}"/>
    <text x="494" y="43" font-size="9" font-weight="700" fill="{INK}">Desconcentração</text>
    <text x="494" y="56" font-size="8.2" fill="{INK_SOFT}">Cria órgãos (mesma PJ)</text>
    <rect x="486" y="70" width="184" height="36" fill="#FFFFFF" stroke="{INK}"/>
    <text x="494" y="85" font-size="9" font-weight="700" fill="{INK}">Descentralização</text>
    <text x="494" y="98" font-size="8.2" fill="{INK_SOFT}">Outra PJ (Adm. Indireta)</text>
    """
    return _svg_wrap(120, body)


def svg_iter_criminis() -> str:
    """Cap 10 (10.1 & 10.2): Conceito Tripartido + Linha do Iter Criminis."""
    body = f"""
    <rect x="0" y="0" width="680" height="28" fill="{INK}"/>
    <text x="12" y="18" font-family="{F_MONO}" font-size="8.8" font-weight="700" fill="{GOLD}">CRIME (ANALÍTICO):</text>
    <text x="148" y="18" font-size="9.5" fill="#ECE7DC">Fato Típico (conduta, resultado, nexo, tipicidade)  +  Ilicitude  +  Culpabilidade</text>

    <text x="0" y="48" font-family="{F_MONO}" font-size="8.8" font-weight="700" fill="{GOLD_INK}">ITER CRIMINIS — FASES E CORTES PENAIS</text>
    <!-- 4 etapas -->
    <rect x="0" y="58" width="142" height="34" fill="{PAPER_WARM}" stroke="{LINE}"/>
    <text x="71" y="74" text-anchor="middle" font-family="{F_HEAD}" font-size="10" font-weight="700" fill="{INK_MUTED}">1. COGITAÇÃO</text>
    <text x="71" y="86" text-anchor="middle" font-size="8" fill="{INK_MUTED}">Interna · Impunível</text>
    <line x1="142" y1="75" x2="170" y2="75" stroke="{INK}" stroke-width="1.2" marker-end="url(#arr-k)"/>

    <rect x="173" y="58" width="142" height="34" fill="{PAPER_WARM}" stroke="{LINE}"/>
    <text x="244" y="74" text-anchor="middle" font-family="{F_HEAD}" font-size="10" font-weight="700" fill="{INK}">2. PREPARAÇÃO</text>
    <text x="244" y="86" text-anchor="middle" font-size="8" fill="{INK_MUTED}">Regra: impunível</text>
    <line x1="315" y1="75" x2="343" y2="75" stroke="{INK}" stroke-width="1.2" marker-end="url(#arr-k)"/>

    <rect x="346" y="58" width="148" height="34" fill="{PANEL_TINT}" stroke="{GOLD_D}" stroke-width="1.4"/>
    <text x="420" y="74" text-anchor="middle" font-family="{F_HEAD}" font-size="10" font-weight="700" fill="{INK}">3. EXECUÇÃO</text>
    <text x="420" y="86" text-anchor="middle" font-size="8" fill="{GOLD_INK}">Início da punibilidade</text>
    <line x1="494" y1="75" x2="522" y2="75" stroke="{INK}" stroke-width="1.2" marker-end="url(#arr-k)"/>

    <rect x="525" y="58" width="155" height="34" fill="{INK}"/>
    <text x="602" y="74" text-anchor="middle" font-family="{F_HEAD}" font-size="10" font-weight="700" fill="{GOLD}">4. CONSUMAÇÃO</text>
    <text x="602" y="86" text-anchor="middle" font-size="8" fill="#ECE7DC">Todos elementos do tipo</text>

    <!-- Desdobramentos -->
    <line x1="382" y1="92" x2="382" y2="112" stroke="{GOLD_INK}" stroke-width="1.2"/>
    <line x1="458" y1="92" x2="458" y2="112" stroke="{INK}" stroke-width="1.2"/>
    <line x1="602" y1="92" x2="602" y2="112" stroke="{INK}" stroke-width="1.2"/>

    <rect x="0" y="112" width="222" height="36" fill="{PAPER_WARM}" stroke="{LINE}"/>
    <text x="10" y="126" font-size="8.6" font-weight="700" fill="{INK}">Desistência Voluntária (art. 15)</text>
    <text x="10" y="139" font-size="8" fill="{INK_SOFT}">Agente para; responde só pelo feito</text>

    <rect x="230" y="112" width="222" height="36" fill="{PAPER_WARM}" stroke="{LINE}"/>
    <text x="240" y="126" font-size="8.6" font-weight="700" fill="{INK}">Tentativa / Arrep. Eficaz</text>
    <text x="240" y="139" font-size="8" fill="{INK_SOFT}">Impedimento alheio vs evita resultado</text>

    <rect x="460" y="112" width="220" height="36" fill="{PANEL_TINT}" stroke="{GOLD_D}"/>
    <text x="470" y="126" font-size="8.6" font-weight="700" fill="{GOLD_INK}">Arrep. Posterior (art. 16)</text>
    <text x="470" y="139" font-size="8" fill="{INK_SOFT}">Sem violência · repara antes denúncia</text>
    """
    return _svg_wrap(154, body)


def svg_crimes_patrimoniais() -> str:
    """Cap 10 (10.6): Matriz diferencial Furto × Roubo × Extorsão × Apropriação × Receptação."""
    rows = [
        ("FURTO", "Subtrair coisa alheia móvel", "SEM violência ou grave ameaça"),
        ("ROUBO", "Subtrair mediante violência/ameaça", "Ou redução da capacidade de resistência"),
        ("EXTORSÃO", "Constranger a fazer/tolerar/omitir", "Com violência/ameaça visando vantagem"),
        ("APROPR. INDÉBITA", "Apropriar-se de coisa que já detinha", "Posse/detenção prévia lícita"),
        ("RECEPTAÇÃO", "Adquirir, receber, transportar, ocultar", "Coisa que sabe ser produto de crime"),
    ]
    parts = [
        f'<rect x="0" y="0" width="680" height="22" fill="{INK}"/>',
        f'<text x="10" y="15" font-family="{F_MONO}" font-size="8.5" font-weight="700" fill="{GOLD}">TIPO PENAL</text>',
        f'<text x="165" y="15" font-family="{F_MONO}" font-size="8.5" font-weight="700" fill="{GOLD}">NÚCLEO DA CONDUTA</text>',
        f'<text x="440" y="15" font-family="{F_MONO}" font-size="8.5" font-weight="700" fill="{GOLD}">ELEMENTO DISTINTIVO</text>',
    ]
    for i, (tp, cond, dist) in enumerate(rows):
        y = 22 + i * 24
        bg = PAPER_WARM if i % 2 == 0 else "#FFFFFF"
        parts.append(f'<rect x="0" y="{y}" width="680" height="24" fill="{bg}" stroke="{LINE}" stroke-width="0.6"/>')
        parts.append(f'<text x="10" y="{y+16}" font-family="{F_MONO}" font-size="8.6" font-weight="700" fill="{GOLD_INK}">{tp}</text>')
        parts.append(f'<text x="165" y="{y+16}" font-size="9" font-weight="600" fill="{INK}">{cond}</text>')
        parts.append(f'<text x="440" y="{y+16}" font-size="8.8" fill="{INK_SOFT}">{dist}</text>')
    return _svg_wrap(146, "".join(parts))


def svg_maria_da_penha() -> str:
    """Cap 11 (11.5): 5 Formas de Violência (Art. 7º) + Protocolo de Atendimento."""
    forms = ["FÍSICA", "PSICOLÓGICA", "SEXUAL", "PATRIMONIAL", "MORAL"]
    parts = [f'<text x="0" y="14" font-family="{F_MONO}" font-size="8.8" font-weight="700" fill="{GOLD_INK}">LEI MARIA DA PENHA (LEI 11.340/2006, ART. 7º) — CINCO FORMAS DE VIOLÊNCIA</text>']
    for i, fm in enumerate(forms):
        x = i * 137
        parts.append(f'<rect x="{x}" y="22" width="131" height="28" fill="{INK if i in (0,2,4) else PANEL_TINT}" stroke="{GOLD_D}"/>')
        parts.append(f'<text x="{x+65}" y="40" text-anchor="middle" font-family="{F_HEAD}" font-size="10" font-weight="700" fill="{GOLD if i in (0,2,4) else INK}">{fm}</text>')

    prot = ["01 Acolher sem culpabilizar", "02 Preservar integridade", "03 Registrar fatos c/ precisão", "04 Acionar rede de proteção"]
    parts.append(f'<text x="0" y="70" font-family="{F_MONO}" font-size="8.5" font-weight="700" fill="{INK}">CONDUTA POLICIAL OPERACIONAL</text>')
    for i, pr in enumerate(prot):
        x = i * 172
        parts.append(f'<rect x="{x}" y="78" width="164" height="28" fill="{PAPER_WARM}" stroke="{LINE}"/>')
        parts.append(f'<text x="{x+8}" y="96" font-size="8.6" font-weight="600" fill="{INK}">{pr}</text>')
    return _svg_wrap(112, "".join(parts))


def svg_verbos_cpm() -> str:
    """Cap 12 (12.6): Matriz de verbos nucleares e distinções do Código Penal Militar."""
    rows = [
        ("CONCUSSÃO", "EXIGIR", "Vantagem indevida em razão da função"),
        ("CORRUPÇÃO PASSIVA", "SOLICITAR / RECEBER / ACEITAR", "Promessa ou vantagem indevida"),
        ("PECULATO / PEC.-FURTO", "APROPRIAR / DESVIAR / SUBTRAIR", "Bem móvel valendo-se do cargo"),
        ("PREVARICAÇÃO", "RETARDAR / DEIXAR DE PRATICAR", "Para interesse ou sentimento pessoal"),
        ("MOTIM × REVOLTA", "INDISCIPLINA COLETIVA", "Revolta = forma qualificada (com armas)"),
        ("DESERÇÃO × ABANDONO", "AUSÊNCIA × DEIXAR POSTO", "Prazo legal vs deixar posto antes do fim"),
    ]
    parts = [
        f'<rect x="0" y="0" width="680" height="22" fill="{INK}"/>',
        f'<text x="10" y="15" font-family="{F_MONO}" font-size="8.5" font-weight="700" fill="{GOLD}">CRIME MILITAR</text>',
        f'<text x="180" y="15" font-family="{F_MONO}" font-size="8.5" font-weight="700" fill="{GOLD}">VERBO NUCLEAR / NÚCLEO</text>',
        f'<text x="415" y="15" font-family="{F_MONO}" font-size="8.5" font-weight="700" fill="{GOLD}">CHAVE DE PROVA</text>',
    ]
    for i, (cr, vb, ch) in enumerate(rows):
        y = 22 + i * 24
        bg = PAPER_WARM if i % 2 == 0 else "#FFFFFF"
        parts.append(f'<rect x="0" y="{y}" width="680" height="24" fill="{bg}" stroke="{LINE}" stroke-width="0.6"/>')
        parts.append(f'<text x="10" y="{y+16}" font-family="{F_MONO}" font-size="8.3" font-weight="700" fill="{INK}">{cr}</text>')
        parts.append(f'<text x="180" y="{y+16}" font-family="{F_MONO}" font-size="8.3" font-weight="700" fill="{GOLD_INK}">{vb}</text>')
        parts.append(f'<text x="415" y="{y+16}" font-size="8.7" fill="{INK_SOFT}">{ch}</text>')
    return _svg_wrap(170, "".join(parts))


def svg_estrutura_redacao() -> str:
    """Cap 13 (13.1): Anatomia dos 4 parágrafos da dissertação argumentativa."""
    blocks = [
        ("P1", "INTRODUÇÃO", "Contexto do tema", "Tese + 2 eixos"),
        ("P2", "DESENVOLV. 1", "Eixo argumentativo 1", "Causa/conseq./dado"),
        ("P3", "DESENVOLV. 2", "Eixo argumentativo 2", "Contraponto e resposta"),
        ("P4", "CONCLUSÃO", "Retomada da tese", "Agente·Ação·Meio·Fim"),
    ]
    parts = [f'<text x="0" y="14" font-family="{F_MONO}" font-size="8.8" font-weight="700" fill="{GOLD_INK}">ARQUITETURA DISSERTATIVA EM 4 PARÁGRAFOS</text>']
    for i, (p, tit, l1, l2) in enumerate(blocks):
        x = i * 172
        parts.append(f'<rect x="{x}" y="24" width="160" height="72" fill="{PAPER_WARM}" stroke="{GOLD_D if i in (0,3) else LINE}"/>')
        parts.append(f'<rect x="{x}" y="24" width="160" height="22" fill="{INK}"/>')
        parts.append(f'<text x="{x+10}" y="39" font-family="{F_MONO}" font-size="8.5" font-weight="700" fill="{GOLD}">{p}</text>')
        parts.append(f'<text x="{x+34}" y="39" font-family="{F_HEAD}" font-size="9.5" font-weight="700" fill="#ECE7DC">{tit}</text>')
        parts.append(f'<text x="{x+10}" y="64" font-size="9" font-weight="600" fill="{INK}">{l1}</text>')
        parts.append(f'<text x="{x+10}" y="80" font-size="8.4" fill="{INK_SOFT}">{l2}</text>')
        if i < 3:
            parts.append(f'<line x1="{x+160}" y1="60" x2="{x+170}" y2="60" stroke="{INK}" stroke-width="1.2" marker-end="url(#arr-k)"/>')
    return _svg_wrap(102, "".join(parts))


def svg_sessao_90min_metas() -> str:
    """Cap 14 (14.1 & 14.3): Barra da sessão de 90 min + Escada de metas."""
    body = f"""
    <text x="0" y="14" font-family="{F_MONO}" font-size="8.8" font-weight="700" fill="{GOLD_INK}">BLOCO PADRÃO DE 90 MINUTOS DE ESTUDO ATIVO</text>
    <rect x="0" y="24" width="264" height="30" fill="{INK}"/>
    <text x="12" y="43" font-family="{F_MONO}" font-size="9.2" font-weight="700" fill="#ECE7DC">35 MIN · TEORIA (39%)</text>
    <rect x="266" y="24" width="302" height="30" fill="{GOLD}"/>
    <text x="278" y="43" font-family="{F_MONO}" font-size="9.2" font-weight="700" fill="{INK}">40 MIN · QUESTÕES (44%)</text>
    <rect x="570" y="24" width="110" height="30" fill="{PANEL_TINT}" stroke="{GOLD_D}"/>
    <text x="580" y="43" font-family="{F_MONO}" font-size="8.5" font-weight="700" fill="{GOLD_INK}">15M REVISÃO</text>

    <text x="0" y="76" font-family="{F_MONO}" font-size="8.8" font-weight="700" fill="{INK}">PROGRESSÃO DE DESEMPENHO POR DISCIPLINA</text>
    <rect x="0" y="86" width="218" height="34" fill="{PAPER_WARM}" stroke="{LINE}"/>
    <text x="10" y="101" font-family="{F_MONO}" font-size="8.2" font-weight="700" fill="{INK_MUTED}">FASE 01 · DIAGNÓSTICO</text>
    <text x="10" y="114" font-size="9" fill="{INK}">80 questões p/ mapear lacunas</text>
    <line x1="218" y1="103" x2="229" y2="103" stroke="{INK}" stroke-width="1.2" marker-end="url(#arr-k)"/>

    <rect x="231" y="86" width="218" height="34" fill="{PAPER_WARM}" stroke="{GOLD_D}"/>
    <text x="241" y="101" font-family="{F_MONO}" font-size="8.2" font-weight="700" fill="{GOLD_INK}">FASE 02 · CONSOLIDAÇÃO</text>
    <text x="241" y="114" font-size="9" font-weight="600" fill="{INK}">Meta inicial: 70% pós-estudo</text>
    <line x1="449" y1="103" x2="460" y2="103" stroke="{INK}" stroke-width="1.2" marker-end="url(#arr-k)"/>

    <rect x="462" y="86" width="218" height="34" fill="{INK}"/>
    <text x="472" y="101" font-family="{F_MONO}" font-size="8.2" font-weight="700" fill="{GOLD}">FASE 03 · NÍVEL DE PROVA</text>
    <text x="472" y="114" font-size="9" font-weight="600" fill="#ECE7DC">80–85% em inéditas c/ tempo</text>
    """
    return _svg_wrap(126, body)
