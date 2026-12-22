"""Registro visual unificado: 30 diagramas SVG + 6 ilustrações editoriais + 5 pranchas/mapas."""

from __future__ import annotations

import base64
from dataclasses import dataclass
from pathlib import Path
from typing import Callable

from . import diagrams_especificos as de
from . import diagrams_extras as dx
from . import diagrams_gerais as dg

ROOT_DIR = Path(__file__).resolve().parent.parent
IMG_DIR = ROOT_DIR / "assets" / "img_pmba"


@dataclass
class VisualFigure:
    fig_num: str
    kind: str  # "svg" | "photo" | "illust" | "map_single" | "map_pair"
    caption: str
    source: str
    svg_html: str = ""
    img_uri: str = ""
    photo_filter: str = ""
    notes: list[str] | None = None


def _img_uri(filename: str) -> str:
    p = IMG_DIR / filename
    if not p.exists():
        return ""
    ext = p.suffix.lower().lstrip(".")
    mime = "image/jpeg" if ext in ("jpg", "jpeg") else f"image/{ext}"
    return f"data:{mime};base64,{base64.b64encode(p.read_bytes()).decode('ascii')}"


# 30 diagramas vetoriais SVG ancorados diretamente após cada tópico correspondente
SVG_SLOTS: list[tuple[str, str, str, Callable[[], str], str]] = [
    ("sec-00", "Estrutura da prova anterior", "RAIO-X DA PROVA E CICLO DE REVISÃO ESPAÇADA", dg.svg_raio_x_prova, "Edital SAEB nº 05/2022 (FCC)"),
    ("sec-01", "1.1", "COMPREENSÃO × INTERPRETAÇÃO E PRESSUPOSTO × SUBENTENDIDO", dx.svg_interpretacao_pressuposto, "Interpretação textual FCC"),
    ("sec-01", "1.3", "QUADRO-SÍNTESE DE ACENTUAÇÃO GRÁFICA", dg.svg_acentuacao_quadro, "Acordo Ortográfico vigente"),
    ("sec-01", "1.5", "FLUXOGRAMA DE DECISÃO — USO DA CRASE", dg.svg_fluxograma_crase, "Síntese normativa"),
    ("sec-01", "1.7", "REGRA DA VÍRGULA E MAPA DE CONECTIVOS", dx.svg_pontuacao_conectivos, "Pontuação e coesão"),
    ("sec-02", "2.2", "PEGADINHA PERCENTUAL (+20% / -20%) E FÓRMULAS DE JUROS / PA / PG", dx.svg_porcentagem_juros_papg, "Matemática Financeira e Sequências"),
    ("sec-02", "2.5", "FUNÇÃO QUADRÁTICA E TRIGONOMETRIA NO TRIÂNGULO RETÂNGULO", dg.svg_matematica_funcoes_geo, "Geometria e Álgebra"),
    ("sec-02", "2.7", "ÁRVORE DE DECISÃO — ANÁLISE COMBINATÓRIA", dg.svg_combinatoria_decisao, "Permutação × Arranjo × Combinação"),
    ("sec-02", "2.8", "PAINEL DE ÁREAS PLANAS E VOLUMES SÓLIDOS", dx.svg_geometria_areas_volumes, "Geometria Métrica"),
    ("sec-03", "3.3", "LINHA CRONOLÓGICA — DO BRASIL COLÔNIA À NOVA REPÚBLICA", dg.svg_linha_tempo_brasil, "Marcos institucionais 1500–1988"),
    ("sec-03", "3.4", "PAINEL COMPARATIVO — MARCOS E REVOLTAS NA BAHIA", dg.svg_revoltas_bahia, "Síntese comparativa estadual"),
    ("sec-04", "4.3", "PERFIL DE RELEVO E DISTINÇÃO MATRIZ ENERGÉTICA × ELÉTRICA", dg.svg_relevo_e_energia, "Geomorfologia e Energia"),
    ("sec-05", "5.3", "DIMENSÕES DA GLOBALIZAÇÃO E CHECAGEM ANTI-DESINFORMAÇÃO", dg.svg_globalizacao_desinfo, "Atualidades & TIC"),
    ("sec-06", "6.4", "PLANILHA ELETRÔNICA — REFERÊNCIAS ($A$1) E FUNÇÕES COBRADAS", dx.svg_planilha_excel, "Excel / Calc"),
    ("sec-06", "6.7", "ARQUITETURA DE REDES, NUVEM E ATALHOS ESSENCIAIS", dg.svg_informatica_redes_nuvem, "Redes e Computação em Nuvem"),
    ("sec-06", "6.7", "MATRIZ DE MALWARES E CONTROLE DE ACESSO", dx.svg_malwares_seguranca, "Segurança da Informação"),
    ("sec-07", "7.2", "REMÉDIOS CONSTITUCIONAIS E INVIOLABILIDADE DOMICILIAR", de.svg_remedios_domicilio, "Constituição Federal, art. 5º"),
    ("sec-07", "7.5", "PRINCÍPIOS LIMPE E SEGURANÇA PÚBLICA (ART. 37 E ART. 144)", de.svg_seguranca_art144, "Constituição Federal / PMBA"),
    ("sec-07", "7.6", "HIERARQUIA NORMATIVA — CF/1988 × CONSTITUIÇÃO DA BAHIA", dx.svg_piramide_normas, "Simetria constitucional"),
    ("sec-08", "8.5", "TRATADOS INTERNACIONAIS E ESCALA DO USO DA FORÇA", de.svg_dh_tratados_forca, "Direitos Humanos na atividade policial"),
    ("sec-09", "9.3", "ELEMENTOS (CO-FI-FO-MO-OB) E ATRIBUTOS DO ATO ADMINISTRATIVO", dx.svg_elementos_atributos_ato, "Direito Administrativo"),
    ("sec-09", "9.4", "ABUSO DE PODER, DESFAZIMENTO DE ATOS E ORGANIZAÇÃO", de.svg_poderes_atos_adm, "Poderes e Atos"),
    ("sec-10", "10.2", "CONCEITO TRIPARTIDO E FASES DO ITER CRIMINIS", de.svg_iter_criminis, "Código Penal — Parte Geral"),
    ("sec-10", "10.3", "EXCLUDENTES DE ILICITUDE (ART. 23) E EXCESSO PUNÍVEL", dx.svg_excludentes_ilicitude, "Código Penal — Parte Geral"),
    ("sec-10", "10.6", "MATRIZ DIFERENCIAL — CRIMES PATRIMONIAIS", de.svg_crimes_patrimoniais, "Código Penal — Parte Especial"),
    ("sec-11", "11.5", "LEI MARIA DA PENHA — VIOLÊNCIAS E CONDUTA POLICIAL", de.svg_maria_da_penha, "Lei nº 11.340/2006, art. 7º"),
    ("sec-12", "12.4", "CRIMES CONTRA O SERVIÇO E DEVER MILITAR", dx.svg_crimes_servico_cpm, "Código Penal Militar"),
    ("sec-12", "12.6", "MATRIZ DE VERBOS NUCLEARES — CÓDIGO PENAL MILITAR", de.svg_verbos_cpm, "Decreto-Lei nº 1.001/1969"),
    ("sec-13", "13.1", "ARQUITETURA DISSERTATIVA EM 4 PARÁGRAFOS", de.svg_estrutura_redacao, "Redação Dissertativo-Argumentativa"),
    ("sec-14", "14.3", "BLOCO DE 90 MINUTOS E ESCADA DE DESEMPENHO", de.svg_sessao_90min_metas, "Planejamento e Simulados"),
]


def build_section_visuals() -> dict[tuple[str, str], list[VisualFigure]]:
    """Retorna mapa (sec_id, anchor_key) -> lista de figuras numeradas FIG. 01..FIG. 41."""
    mapping: dict[tuple[str, str], list[VisualFigure]] = {}
    fig_counter = 1

    def add(sec_id: str, key: str, fig: VisualFigure) -> None:
        nonlocal fig_counter
        mapping.setdefault((sec_id, key), []).append(fig)
        fig_counter += 1

    # 30 diagramas SVG
    for sec_id, key, caption, fn, src in SVG_SLOTS:
        add(sec_id, key, VisualFigure(
            fig_num=f"FIG. {fig_counter:02d}",
            kind="svg",
            caption=caption,
            source=src,
            svg_html=fn(),
        ))

    # 6 Ilustrações editoriais tinta & ouro
    add("sec-01", "1.8", VisualFigure(
        fig_num=f"FIG. {fig_counter:02d}", kind="illust",
        caption="SÍNTESE EDITORIAL — PRECISÃO GRAMATICAL E ESTRUTURAÇÃO DE TEXTO",
        source="Ilustração editorial Manual do Mike", img_uri=_img_uri("ilust-01-portugues.jpg"),
    ))
    add("sec-03", "3.1", VisualFigure(
        fig_num=f"FIG. {fig_counter:02d}", kind="illust",
        caption="SALVADOR HISTÓRICA — PRIMEIRA CAPITAL DO BRASIL E SEDE DO GOVERNO-GERAL (1549)",
        source="Ilustração editorial Manual do Mike", img_uri=_img_uri("ilust-02-bahia-historia.jpg"),
    ))
    add("sec-04", "4.4", VisualFigure(
        fig_num=f"FIG. {fig_counter:02d}", kind="illust",
        caption="PAISAGENS DA BAHIA — RELEVOS DE CHAPADA E SEMIÁRIDO DA CAATINGA",
        source="Ilustração editorial Manual do Mike", img_uri=_img_uri("ilust-03-caatinga-geografia.jpg"),
    ))
    add("sec-06", "6.1", VisualFigure(
        fig_num=f"FIG. {fig_counter:02d}", kind="illust",
        caption="ARQUITETURA DE SISTEMAS — CONECTIVIDADE, REDES E SEGURANÇA DIGITAL",
        source="Ilustração editorial Manual do Mike", img_uri=_img_uri("ilust-04-informatica.jpg"),
    ))
    add("sec-07", "7.1", VisualFigure(
        fig_num=f"FIG. {fig_counter:02d}", kind="illust",
        caption="FUNDAMENTOS CONSTITUCIONAIS — ESTADO DEMOCRÁTICO DE DIREITO E JUSTIÇA",
        source="Ilustração editorial Manual do Mike", img_uri=_img_uri("ilust-05-direito-justica.jpg"),
    ))
    add("sec-14", "14.4", VisualFigure(
        fig_num=f"FIG. {fig_counter:02d}", kind="illust",
        caption="CONDICIONAMENTO PROGRESSIVO E CONTROLE DE TEMPO PARA O TAF",
        source="Ilustração editorial Manual do Mike", img_uri=_img_uri("ilust-06-taf-disciplina.jpg"),
    ))

    # 5 Pranchas fotográficas e cartográficas reais
    add("sec-03", "3.4", VisualFigure(
        fig_num=f"FIG. {fig_counter:02d}", kind="photo",
        caption="MONUMENTO AO 2 DE JULHO (SALVADOR) — MARCO DA INDEPENDÊNCIA DA BAHIA (1823)",
        source="Wikimedia Commons (CC BY-SA 4.0) · Tratamento monocromático",
        img_uri=_img_uri("historia-2-de-julho.jpg"), photo_filter="archival",
    ))
    add("sec-04", "4.5", VisualFigure(
        fig_num=f"FIG. {fig_counter:02d}", kind="map_single",
        caption="MAPA OFICIAL DOS BIOMAS DO BRASIL — DESTAQUE PARA CAATINGA, CERRADO E MATA ATLÂNTICA",
        source="IBGE / Wikimedia Commons (Domínio Público)",
        img_uri=_img_uri("mapa-biomas-brasil.png"),
    ))
    add("sec-04", "4.6", VisualFigure(
        fig_num=f"FIG. {fig_counter:02d}", kind="map_pair",
        caption="DIVISÃO REGIONAL DA BAHIA — EIXOS ECONÔMICOS E LOGÍSTICOS COBRADOS EM PROVA",
        source="IBGE / Wikimedia Commons (CC BY-SA)",
        img_uri=_img_uri("mapa-bahia-meso.png"),
        notes=[
            "RMS e Recôncavo: polo industrial, petroquímico e concentração de serviços.",
            "Feira de Santana: principal entroncamento rodoviário conectando litoral e interior.",
            "Oeste Baiano (MATOPIBA / Cerrado): fronteira de agronegócio de grãos.",
            "Vale do São Francisco (Norte/Juazeiro): fruticultura irrigada na Caatinga.",
        ],
    ))
    add("sec-09", "9.5", VisualFigure(
        fig_num=f"FIG. {fig_counter:02d}", kind="photo",
        caption="POLICIAMENTO OSTENSIVO E ATUAÇÃO TÁTICA — CAATINGA / PMBA",
        source="Acervo Manual do Mike (manualdomike.com.br)",
        img_uri=_img_uri("pmba-caatinga-patrulha.jpg"),
    ))
    add("sec-14", "14.5", VisualFigure(
        fig_num=f"FIG. {fig_counter:02d}", kind="photo",
        caption="CONSTÂNCIA E DISCIPLINA — DO PLANEJAMENTO DIÁRIO À CONQUISTA DA FARDA",
        source="Acervo Manual do Mike (manualdomike.com.br)",
        img_uri=_img_uri("estrategia-tropa-amanhecer.jpg"),
    ))

    return mapping


def load_cover_assets() -> dict[str, str]:
    """Carrega imagens opacas pré-compostas (zero SMask / zero gradiente CSS) para capa e contracapa."""
    return {
        "hero_baked": _img_uri("capa-baked-a4.jpg"),
        "back_baked": _img_uri("contracapa-baked-a4.jpg"),
        "emblem_opaque": _img_uri("emblema-mike-opaque.jpg"),
        "brasao_opaque": _img_uri("brasao-pmba-opaque.jpg"),
    }
