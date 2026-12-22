"""Enriquecimento semântico de leitura (lead-ins, âncoras legais e pontos de prova) sem alterar palavras."""

from __future__ import annotations

import re

_LINK_RE = re.compile(r'(<a\b[^>]*>.*?</a>|<[^>]+>)', re.IGNORECASE | re.DOTALL)
_LAW_RE = re.compile(
    r'\b((?:arts?\.\s*\d+[º°]?(?:\s*(?:,|a|e|§)\s*[\dº°§]+)*)'
    r'|(?:Lei(?:\s+(?:estadual|federal))?\s*(?:n[º°]\s*)?[\d.]+/\d{4})'
    r'|(?:Decreto(?:-Lei)?\s*(?:n[º°]\s*)?[\d.]+/\d{4})'
    r'|(?:SAEB\s*n[º°]\s*\d+/\d{4}))\b',
    re.IGNORECASE,
)
_TRAP_RE = re.compile(
    r'^(?:Não\s+confunda|Cuidado\s+com|Atenção\s+a:|Não\s+trate|Não\s+conclua|Não\s+memorize)\b',
    re.IGNORECASE,
)


def _apply_outside_tags(html_str: str, fn) -> str:
    parts = _LINK_RE.split(html_str)
    for i in range(0, len(parts), 2):
        if parts[i]:
            parts[i] = fn(parts[i])
    return "".join(parts)


def enrich_scannable_html(html_str: str) -> tuple[str, bool]:
    """Destaca termos-chave antes de ':' e citações legais; retorna (html, tem_lead_term)."""
    if not html_str:
        return html_str, False

    has_lead = False
    plain_start = re.sub(r"<[^>]+>", "", html_str).strip()

    # 1. Lead-in no início do item (ex.: "Crase é..." -> não, apenas "Obrigatória: ...")
    m_lead = re.match(r"^([A-ZÁÉÍÓÚÂÊÔÃÕÇ][^:<>]{1,46}):(\s+)(.+)$", html_str)
    if m_lead and not m_lead.group(1).lower().startswith(("http", "https", "edital 2022", "situação")):
        term = m_lead.group(1)
        if "<strong>" not in term and "href=" not in term:
            html_str = f'<strong class="lead-term">{term}:</strong>{m_lead.group(2)}{m_lead.group(3)}'
            has_lead = True

    # 2. Sub-definições internas após ponto final ou ponto-e-vírgula (ex.: ". Interpretação: ...")
    def highlight_subterms(seg: str) -> str:
        return re.sub(
            r"([.;]\s+)([A-ZÁÉÍÓÚÂÊÔÃÕÇ][A-Za-zÀ-ÿ0-9º°/\-\s]{1,30}):(\s+)",
            r'\1<strong class="lead-term">\2:</strong>\3',
            seg,
        )

    html_str = _apply_outside_tags(html_str, highlight_subterms)

    # 3. Citações legais e normativas exatas
    def highlight_laws(seg: str) -> str:
        return _LAW_RE.sub(r'<span class="law-ref">\1</span>', seg)

    html_str = _apply_outside_tags(html_str, highlight_laws)

    # Verifica se iniciou com strong de termo (incluindo se veio pronto do DOCX)
    if not has_lead and re.match(r"^<strong>[^<:]{2,46}:</strong>", html_str):
        has_lead = True
    if not has_lead and re.match(r"^[A-ZÁÉÍÓÚÂÊÔÃÕÇ][^:]{1,40}:", plain_start) and not plain_start.lower().startswith("http"):
        has_lead = True

    return html_str, has_lead


def is_exam_trap(html_str: str) -> bool:
    plain = re.sub(r"<[^>]+>", "", html_str).strip()
    return bool(_TRAP_RE.search(plain))
