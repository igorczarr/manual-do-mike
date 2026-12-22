"""Diagramas vetoriais SVG extras (10 novos recursos didáticos de alta retenção) — Manual do Mike."""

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


def svg_interpretacao_pressuposto() -> str:
    """Cap 01 (1.1): Compreensão × Interpretação + Pressuposto × Subentendido."""
    body = f"""
    <rect x="0" y="0" width="332" height="106" fill="{PAPER_WARM}" stroke="{LINE}"/>
    <rect x="0" y="0" width="332" height="22" fill="{INK}"/>
    <text x="10" y="15" font-family="{F_HEAD}" font-size="10" font-weight="700" fill="{GOLD}">COMPREENSÃO × INTERPRETAÇÃO</text>
    <text x="10" y="40" font-family="{F_MONO}" font-size="8.5" font-weight="700" fill="{INK}">COMPREENSÃO (NO TEXTO)</text>
    <text x="10" y="54" font-size="9" fill="{INK_SOFT}">Localizar informação expressa literalmente</text>
    <line x1="10" y1="64" x2="320" y2="64" stroke="{LINE}"/>
    <text x="10" y="80" font-family="{F_MONO}" font-size="8.5" font-weight="700" fill="{GOLD_INK}">INTERPRETAÇÃO (ALÉM DO TEXTO)</text>
    <text x="10" y="94" font-size="9" fill="{INK_SOFT}">Inferir conclusão autorizada, sem extrapolar</text>

    <rect x="348" y="0" width="332" height="106" fill="{PAPER_WARM}" stroke="{LINE}"/>
    <rect x="348" y="0" width="332" height="22" fill="{INK}"/>
    <text x="358" y="15" font-family="{F_HEAD}" font-size="10" font-weight="700" fill="{GOLD}">PRESSUPOSTO × SUBENTENDIDO</text>
    <text x="358" y="40" font-family="{F_MONO}" font-size="8.5" font-weight="700" fill="{INK}">PRESSUPOSTO (MARCA LINGUÍSTICA)</text>
    <text x="358" y="54" font-size="9" fill="{INK_SOFT}">Sugerido por verbo/advérbio (ex.: "parou de...")</text>
    <line x1="358" y1="64" x2="668" y2="64" stroke="{LINE}"/>
    <text x="358" y="80" font-family="{F_MONO}" font-size="8.5" font-weight="700" fill="{GOLD_INK}">SUBENTENDIDO (CONTEXTO)</text>
    <text x="358" y="94" font-size="9" fill="{INK_SOFT}">Insinuação dependente da situação comunicativa</text>
    """
    return _svg_wrap(112, body)


def svg_pontuacao_conectivos() -> str:
    """Cap 01 (1.7): Regra de ouro da vírgula + Mapa dos 6 Conectivos."""
    conns = [
        ("CAUSA", "porque, visto que"),
        ("CONSEQUÊNCIA", "portanto, logo"),
        ("CONCESSÃO", "embora, ainda que"),
        ("OPOSIÇÃO", "mas, porém, contudo"),
        ("CONDIÇÃO", "se, caso"),
        ("FINALIDADE", "para que, a fim de"),
    ]
    parts = [
        f'<rect x="0" y="0" width="680" height="34" fill="{ALERT_BG}" stroke="{ALERT}"/>',
        f'<text x="12" y="21" font-family="{F_MONO}" font-size="8.8" font-weight="700" fill="{ALERT}">PROIBIÇÃO CLÁSSICA DA VÍRGULA:</text>',
        f'<text x="235" y="21" font-family="{F_HEAD}" font-size="10.5" font-weight="700" fill="{INK}">SUJEITO   [ × ]   VERBO   [ × ]   COMPLEMENTO</text>',
        f'<text x="0" y="54" font-family="{F_MONO}" font-size="8.5" font-weight="700" fill="{GOLD_INK}">VALOR SEMÂNTICO DOS CONECTIVOS (COESÃO E REESCRITA FCC)</text>',
    ]
    for i, (val, ex) in enumerate(conns):
        col = i % 3
        row = i // 3
        x = col * 230
        y = 62 + row * 34
        parts.append(f'<rect x="{x}" y="{y}" width="220" height="28" fill="{PAPER_WARM}" stroke="{LINE}"/>')
        parts.append(f'<rect x="{x}" y="{y}" width="3" height="28" fill="{GOLD}"/>')
        parts.append(f'<text x="{x+10}" y="{y+12}" font-family="{F_MONO}" font-size="8" font-weight="700" fill="{GOLD_INK}">{val}</text>')
        parts.append(f'<text x="{x+10}" y="{y+23}" font-size="8.8" fill="{INK}">{ex}</text>')
    return _svg_wrap(130, "".join(parts))


def svg_porcentagem_juros_papg() -> str:
    """Cap 02 (2.2 & 2.3): Pegadinha +20%/-20% + Painel Juros & PA/PG."""
    body = f"""
    <rect x="0" y="0" width="332" height="106" fill="{PAPER_WARM}" stroke="{LINE}"/>
    <text x="10" y="18" font-family="{F_MONO}" font-size="8.5" font-weight="700" fill="{ALERT}">ARMADILHA: +20% SEGUIDO DE -20%</text>
    <rect x="10" y="28" width="76" height="32" fill="{INK}"/>
    <text x="48" y="48" text-anchor="middle" font-family="{F_MONO}" font-size="10" font-weight="700" fill="#ECE7DC">100</text>
    <line x1="86" y1="44" x2="112" y2="44" stroke="{INK}" stroke-width="1.2" marker-end="url(#arr-k)"/>
    <text x="90" y="36" font-family="{F_MONO}" font-size="7.8" fill="{GOLD_INK}">×1,20</text>

    <rect x="115" y="28" width="76" height="32" fill="{PANEL_TINT}" stroke="{GOLD_D}"/>
    <text x="153" y="48" text-anchor="middle" font-family="{F_MONO}" font-size="10" font-weight="700" fill="{INK}">120</text>
    <line x1="191" y1="44" x2="217" y2="44" stroke="{ALERT}" stroke-width="1.2"/>
    <text x="195" y="36" font-family="{F_MONO}" font-size="7.8" fill="{ALERT}">×0,80</text>

    <rect x="220" y="28" width="100" height="32" fill="{ALERT_BG}" stroke="{ALERT}"/>
    <text x="270" y="48" text-anchor="middle" font-family="{F_MONO}" font-size="10" font-weight="700" fill="{ALERT}">96 (-4%)</text>
    <text x="10" y="80" font-size="8.8" fill="{INK_SOFT}">Fator acumulado: 1,2 × 0,8 = 0,96 (queda de 4%)</text>
    <text x="10" y="95" font-family="{F_MONO}" font-size="8.2" fill="{GOLD_INK}">Nunca volta ao valor inicial!</text>

    <rect x="348" y="0" width="332" height="106" fill="{PAPER_WARM}" stroke="{LINE}"/>
    <text x="358" y="18" font-family="{F_MONO}" font-size="8.5" font-weight="700" fill="{GOLD_INK}">FÓRMULAS DE JUROS E SEQUÊNCIAS</text>
    <text x="358" y="40" font-family="{F_MONO}" font-size="8.8" font-weight="700" fill="{INK}">Juros Simples:</text>
    <text x="458" y="40" font-family="{F_MONO}" font-size="8.8" fill="{INK_SOFT}">J = C·i·t  |  M = C + J</text>
    <text x="358" y="59" font-family="{F_MONO}" font-size="8.8" font-weight="700" fill="{INK}">Juros Compostos:</text>
    <text x="470" y="59" font-family="{F_MONO}" font-size="8.8" fill="{GOLD_INK}">M = C(1 + i)^t</text>
    <line x1="358" y1="68" x2="668" y2="68" stroke="{LINE}"/>
    <text x="358" y="84" font-family="{F_MONO}" font-size="8.4" fill="{INK}">PA: an = a1 + (n-1)r  |  Sn = n(a1 + an)/2</text>
    <text x="358" y="98" font-family="{F_MONO}" font-size="8.4" fill="{INK_SOFT}">PG: an = a1·q^(n-1)   |  Sn = a1(q^n - 1)/(q - 1)</text>
    """
    return _svg_wrap(112, body)


def svg_geometria_areas_volumes() -> str:
    """Cap 02 (2.8): Formas visuais de Áreas Planas e Volumes Sólidos."""
    body = f"""
    <rect x="0" y="0" width="164" height="86" fill="{PAPER_WARM}" stroke="{LINE}"/>
    <rect x="18" y="14" width="52" height="32" fill="#FFFFFF" stroke="{INK}" stroke-width="1.5"/>
    <text x="82" y="28" font-family="{F_HEAD}" font-size="9.5" font-weight="700" fill="{INK}">RETÂNGULO</text>
    <text x="82" y="43" font-family="{F_MONO}" font-size="9" font-weight="700" fill="{GOLD_INK}">A = b · h</text>
    <text x="18" y="70" font-size="8.2" fill="{INK_MUTED}">Perímetro = 2(b+h)</text>

    <rect x="172" y="0" width="164" height="86" fill="{PAPER_WARM}" stroke="{LINE}"/>
    <polygon points="190,46 244,46 217,14" fill="#FFFFFF" stroke="{INK}" stroke-width="1.5"/>
    <text x="252" y="28" font-family="{F_HEAD}" font-size="9.5" font-weight="700" fill="{INK}">TRIÂNGULO</text>
    <text x="252" y="43" font-family="{F_MONO}" font-size="9" font-weight="700" fill="{GOLD_INK}">A = (b · h)/2</text>
    <text x="190" y="70" font-size="8.2" fill="{INK_MUTED}">Base × altura ÷ 2</text>

    <rect x="344" y="0" width="164" height="86" fill="{PAPER_WARM}" stroke="{LINE}"/>
    <polygon points="366,14 402,14 414,46 354,46" fill="#FFFFFF" stroke="{INK}" stroke-width="1.5"/>
    <text x="422" y="28" font-family="{F_HEAD}" font-size="9.5" font-weight="700" fill="{INK}">TRAPÉZIO</text>
    <text x="422" y="43" font-family="{F_MONO}" font-size="8.6" font-weight="700" fill="{GOLD_INK}">(B + b)·h / 2</text>
    <text x="358" y="70" font-size="8.2" fill="{INK_MUTED}">Média das bases × h</text>

    <rect x="516" y="0" width="164" height="86" fill="{PAPER_WARM}" stroke="{LINE}"/>
    <circle cx="546" cy="30" r="17" fill="#FFFFFF" stroke="{INK}" stroke-width="1.5"/>
    <line x1="546" y1="30" x2="563" y2="30" stroke="{GOLD_INK}" stroke-width="1.5"/>
    <text x="572" y="28" font-family="{F_HEAD}" font-size="9.5" font-weight="700" fill="{INK}">CÍRCULO</text>
    <text x="572" y="43" font-family="{F_MONO}" font-size="9" font-weight="700" fill="{GOLD_INK}">A = π · r²</text>
    <text x="530" y="70" font-size="8.2" fill="{INK_MUTED}">Comp.: C = 2πr</text>

    <rect x="0" y="94" width="680" height="30" fill="{PANEL_TINT}" stroke="{GOLD_D}"/>
    <text x="12" y="113" font-family="{F_MONO}" font-size="8.6" font-weight="700" fill="{INK}">VOLUMES:</text>
    <text x="82" y="113" font-size="9" fill="{INK_SOFT}">Prisma / Cilindro = Ab · h   |   Pirâmide / Cone = (Ab · h) / 3   |   Esfera = 4πr³ / 3</text>
    """
    return _svg_wrap(130, body)


def svg_planilha_excel() -> str:
    """Cap 06 (6.4): Grade visual de planilha ($A$1 absoluta vs A1 relativa) e funções."""
    body = f"""
    <rect x="0" y="0" width="320" height="106" fill="{PAPER_WARM}" stroke="{LINE}"/>
    <rect x="0" y="0" width="320" height="22" fill="{INK}"/>
    <text x="10" y="15" font-family="{F_MONO}" font-size="8.5" font-weight="700" fill="{GOLD}">PLANILHA — REFERÊNCIAS DE CÉLULA</text>
    <rect x="12" y="30" width="54" height="18" fill="{PANEL_TINT}" stroke="{LINE}"/><text x="39" y="43" text-anchor="middle" font-family="{F_MONO}" font-size="8" font-weight="700">A</text>
    <rect x="66" y="30" width="76" height="18" fill="{PANEL_TINT}" stroke="{LINE}"/><text x="104" y="43" text-anchor="middle" font-family="{F_MONO}" font-size="8" font-weight="700">B</text>
    <rect x="142" y="30" width="166" height="18" fill="{PANEL_TINT}" stroke="{LINE}"/><text x="225" y="43" text-anchor="middle" font-family="{F_MONO}" font-size="8" font-weight="700">C (FÓRMULA)</text>
    <rect x="12" y="48" width="54" height="22" fill="#FFFFFF" stroke="{LINE}"/><text x="39" y="63" text-anchor="middle" font-family="{F_MONO}" font-size="8.5">10</text>
    <rect x="66" y="48" width="76" height="22" fill="#FFFFFF" stroke="{LINE}"/><text x="104" y="63" text-anchor="middle" font-family="{F_MONO}" font-size="8.5">20</text>
    <rect x="142" y="48" width="166" height="22" fill="#FFFFFF" stroke="{GOLD_D}"/><text x="225" y="63" text-anchor="middle" font-family="{F_MONO}" font-size="8.3" font-weight="700" fill="{GOLD_INK}">=A1+$B$1</text>
    <text x="12" y="88" font-size="8.5" fill="{INK}"><tspan font-weight="700">A1:</tspan> relativa (muda ao copiar) · <tspan font-weight="700" fill="{GOLD_INK}">$B$1:</tspan> absoluta (fixa col./lin.)</text>
    <text x="12" y="100" font-size="8.2" fill="{INK_MUTED}">Mista: $A1 fixa coluna | A$1 fixa linha</text>

    <rect x="336" y="0" width="344" height="106" fill="{PAPER_WARM}" stroke="{LINE}"/>
    <rect x="336" y="0" width="344" height="22" fill="{INK}"/>
    <text x="346" y="15" font-family="{F_MONO}" font-size="8.5" font-weight="700" fill="{GOLD}">FUNÇÕES MAIS COBRADAS (EXCEL / CALC)</text>
    <text x="346" y="42" font-family="{F_MONO}" font-size="8.4" font-weight="700" fill="{INK}">=SE(teste; V; F)</text>
    <text x="466" y="42" font-size="8.6" fill="{INK_SOFT}">Avalia condição lógica</text>
    <text x="346" y="60" font-family="{F_MONO}" font-size="8.4" font-weight="700" fill="{INK}">=CONT.NÚM / VALORES</text>
    <text x="484" y="60" font-size="8.6" fill="{INK_SOFT}">Só números vs não vazias</text>
    <text x="346" y="78" font-family="{F_MONO}" font-size="8.4" font-weight="700" fill="{INK}">=SOMASE / CONT.SE</text>
    <text x="466" y="78" font-size="8.6" fill="{INK_SOFT}">Soma/conta sob critério</text>
    <text x="346" y="96" font-family="{F_MONO}" font-size="8.4" font-weight="700" fill="{GOLD_INK}">=PROCV / PROCX</text>
    <text x="466" y="96" font-size="8.6" fill="{INK_SOFT}">Busca vertical em tabela</text>
    """
    return _svg_wrap(112, body)


def svg_malwares_seguranca() -> str:
    """Cap 06 (6.7): Matriz dos 5 Malwares + Autenticação × Autorização."""
    rows = [
        ("VÍRUS", "Infecta arquivo/programa", "Exige execução pelo usuário para se espalhar"),
        ("WORM", "Autorreplicação em rede", "Propaga-se automaticamente sem arquivo hospedeiro"),
        ("TROJAN", "Disfarce legítimo", "Aparenta utilidade, mas abre acesso/executa ação oculta"),
        ("RANSOMWARE", "Sequestro de dados", "Criptografa arquivos e exige resgate"),
        ("SPYWARE", "Espionagem silenciosa", "Monitora teclas (keylogger), tela ou navegação"),
    ]
    parts = [
        f'<rect x="0" y="0" width="680" height="22" fill="{INK}"/>',
        f'<text x="10" y="15" font-family="{F_MONO}" font-size="8.5" font-weight="700" fill="{GOLD}">MALWARE</text>',
        f'<text x="132" y="15" font-family="{F_MONO}" font-size="8.5" font-weight="700" fill="{GOLD}">MECANISMO</text>',
        f'<text x="320" y="15" font-family="{F_MONO}" font-size="8.5" font-weight="700" fill="{GOLD}">DIFERENCIAL DE PROVA</text>',
    ]
    for i, (m, mec, dif) in enumerate(rows):
        y = 22 + i * 22
        bg = PAPER_WARM if i % 2 == 0 else "#FFFFFF"
        parts.append(f'<rect x="0" y="{y}" width="680" height="22" fill="{bg}" stroke="{LINE}" stroke-width="0.6"/>')
        parts.append(f'<text x="10" y="{y+15}" font-family="{F_MONO}" font-size="8.4" font-weight="700" fill="{ALERT if m=="RANSOMWARE" else GOLD_INK}">{m}</text>')
        parts.append(f'<text x="132" y="{y+15}" font-size="8.8" font-weight="600" fill="{INK}">{mec}</text>')
        parts.append(f'<text x="320" y="{y+15}" font-size="8.6" fill="{INK_SOFT}">{dif}</text>')
    parts.append(f'<rect x="0" y="138" width="680" height="26" fill="{PANEL_TINT}" stroke="{GOLD_D}"/>')
    parts.append(f'<text x="10" y="155" font-family="{F_MONO}" font-size="8.4" font-weight="700" fill="{INK}">CONTROLE:</text>')
    parts.append(f'<text x="86" y="155" font-size="8.8" fill="{INK_SOFT}">Autenticação = confirma identidade (quem é + MFA)  ·  Autorização = define permissões (menor privilégio)</text>')
    return _svg_wrap(170, "".join(parts))


def svg_piramide_normas() -> str:
    """Cap 07 (7.6): Hierarquia normativa (Constituição Federal × Constituição da Bahia)."""
    body = f"""
    <polygon points="340,6 456,42 224,42" fill="{INK}"/>
    <text x="340" y="34" text-anchor="middle" font-family="{F_HEAD}" font-size="9.5" font-weight="700" fill="{GOLD}">CF / 1988</text>
    <polygon points="220,45 460,45 538,80 142,80" fill="{PANEL_TINT}" stroke="{GOLD_D}" stroke-width="1.2"/>
    <text x="340" y="67" text-anchor="middle" font-family="{F_HEAD}" font-size="9" font-weight="700" fill="{INK}">CONSTITUIÇÃO DA BAHIA &amp; LEIS (FEDERAIS / ESTADUAIS)</text>
    <polygon points="138,83 542,83 610,116 70,116" fill="{PAPER_WARM}" stroke="{LINE}"/>
    <text x="340" y="104" text-anchor="middle" font-size="9" font-weight="600" fill="{INK_SOFT}">DECRETOS REGULAMENTARES &amp; ATOS NORMATIVOS PMBA</text>
    <text x="340" y="132" text-anchor="middle" font-family="{F_MONO}" font-size="8.2" fill="{GOLD_INK}">REGRA: norma estadual ou decreto não pode contrariar a Constituição Federal</text>
    """
    return _svg_wrap(138, body)


def svg_elementos_atributos_ato() -> str:
    """Cap 09 (9.3): 5 Elementos (CO-FI-FO-MO-OB) e Atributos do Ato Administrativo."""
    elems = [
        ("CO", "Competência", "Poder legal atribuído"),
        ("FI", "Finalidade", "Interesse público"),
        ("FO", "Forma", "Revestimento legal"),
        ("MO", "Motivo", "Fato e direito"),
        ("OB", "Objeto", "Conteúdo jurídico"),
    ]
    parts = [f'<text x="0" y="14" font-family="{F_MONO}" font-size="8.5" font-weight="700" fill="{GOLD_INK}">CINCO ELEMENTOS DO ATO ADMINISTRATIVO (REQUISITOS DE VALIDADE)</text>']
    for i, (sig, nm, ds) in enumerate(elems):
        x = i * 137
        parts.append(f'<rect x="{x}" y="22" width="131" height="48" fill="{PAPER_WARM}" stroke="{LINE}"/>')
        parts.append(f'<rect x="{x}" y="22" width="26" height="16" fill="{INK}"/>')
        parts.append(f'<text x="{x+13}" y="33" text-anchor="middle" font-family="{F_MONO}" font-size="8.2" font-weight="700" fill="{GOLD}">{sig}</text>')
        parts.append(f'<text x="{x+6}" y="49" font-size="8.8" font-weight="700" fill="{INK}">{nm}</text>')
        parts.append(f'<text x="{x+6}" y="62" font-size="7.8" fill="{INK_MUTED}">{ds}</text>')

    parts.append(f'<rect x="0" y="78" width="680" height="28" fill="{PANEL_TINT}" stroke="{GOLD_D}"/>')
    parts.append(f'<text x="10" y="96" font-family="{F_MONO}" font-size="8.3" font-weight="700" fill="{INK}">ATRIBUTOS:</text>')
    parts.append(f'<text x="92" y="96" font-size="8.8" fill="{INK_SOFT}">Presunção de legitimidade/veracidade · Imperatividade · Autoexecutoriedade (quando prevista/urgente) · Tipicidade</text>')
    return _svg_wrap(112, "".join(parts))


def svg_excludentes_ilicitude() -> str:
    """Cap 10 (10.3): 4 Excludentes de Ilicitude (CP, art. 23) + Excesso punível."""
    items = [
        ("ESTADO DE NECESSIDADE", "Salvar direito próprio ou alheio de perigo atual, inevitável e não provocado"),
        ("LEGÍTIMA DEFESA", "Repelir injusta agressão, atual ou iminente, com uso moderado dos meios"),
        ("ESTRITO CUMPRIMENTO", "Cumprir exatamente dever imposto por lei (ex.: prisão em flagrante)"),
        ("EXERCÍCIO REGULAR", "Praticar conduta autorizada pelo ordenamento jurídico"),
    ]
    parts = [f'<text x="0" y="14" font-family="{F_MONO}" font-size="8.5" font-weight="700" fill="{GOLD_INK}">EXCLUDENTES DE ILICITUDE (CÓDIGO PENAL, ART. 23)</text>']
    for i, (t, d) in enumerate(items):
        col = i % 2
        row = i // 2
        x = col * 344
        y = 22 + row * 40
        parts.append(f'<rect x="{x}" y="{y}" width="336" height="34" fill="{PAPER_WARM}" stroke="{LINE}"/>')
        parts.append(f'<rect x="{x}" y="{y}" width="3.5" height="34" fill="{GOLD}"/>')
        parts.append(f'<text x="{x+10}" y="{y+14}" font-family="{F_MONO}" font-size="8.2" font-weight="700" fill="{INK}">{t}</text>')
        parts.append(f'<text x="{x+10}" y="{y+27}" font-size="8.2" fill="{INK_SOFT}">{d}</text>')
    parts.append(f'<rect x="0" y="106" width="680" height="24" fill="{ALERT_BG}" stroke="{ALERT}"/>')
    parts.append(f'<text x="10" y="122" font-family="{F_MONO}" font-size="8.4" font-weight="700" fill="{ALERT}">ATENÇÃO: O agente responde pelo EXCESSO doloso ou culposo em qualquer das hipóteses.</text>')
    return _svg_wrap(136, "".join(parts))


def svg_crimes_servico_cpm() -> str:
    """Cap 12 (12.4): Quadro diferencial dos Crimes contra o Serviço e Dever Militar."""
    rows = [
        ("DESERÇÃO", "Ausentar-se sem licença por prazo legal", "Exige transcurso do prazo legal da unidade/lugar"),
        ("ABANDONO DE POSTO", "Deixar posto/serviço designado antes do fim", "Sem ordem superior; tutela segurança do serviço"),
        ("DESCUMPR. DE MISSÃO", "Deixar de desempenhar missão recebida", "Inexecução de missão confiada ao militar"),
        ("EMBRIAGUEZ / DORMIR", "Apresentar-se embriagado ou dormir em serviço", "Compromete prontidão em vigilância/serviço"),
    ]
    parts = [
        f'<rect x="0" y="0" width="680" height="22" fill="{INK}"/>',
        f'<text x="10" y="15" font-family="{F_MONO}" font-size="8.5" font-weight="700" fill="{GOLD}">CRIME (CPM)</text>',
        f'<text x="165" y="15" font-family="{F_MONO}" font-size="8.5" font-weight="700" fill="{GOLD}">CONDUTA NUCLEAR</text>',
        f'<text x="425" y="15" font-family="{F_MONO}" font-size="8.5" font-weight="700" fill="{GOLD}">REQUISITO DISTINTIVO</text>',
    ]
    for i, (cr, cond, req) in enumerate(rows):
        y = 22 + i * 24
        bg = PAPER_WARM if i % 2 == 0 else "#FFFFFF"
        parts.append(f'<rect x="0" y="{y}" width="680" height="24" fill="{bg}" stroke="{LINE}" stroke-width="0.6"/>')
        parts.append(f'<text x="10" y="{y+16}" font-family="{F_MONO}" font-size="8.3" font-weight="700" fill="{GOLD_INK}">{cr}</text>')
        parts.append(f'<text x="165" y="{y+16}" font-size="8.8" font-weight="600" fill="{INK}">{cond}</text>')
        parts.append(f'<text x="425" y="{y+16}" font-size="8.5" fill="{INK_SOFT}">{req}</text>')
    return _svg_wrap(122, "".join(parts))
