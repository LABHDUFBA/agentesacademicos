"""Bibliografia do percurso "Entenda".

Os metadados vivem em ``registry/references.csl.json``; este módulo só formata.
Nada de texto bibliográfico escrito à mão nas páginas: se a referência não está no
JSON, ela não existe — e o build falha em vez de publicar citação inventada.

Uso nas páginas (``scripts/content_entenda.py``)::

    <p>Um agente é ... [[cite:franklin-graesser-1997|definição]]</p>

O build troca a marca por uma citação autor–data (ABNT no português, APA 7 no inglês),
acrescenta "Fontes desta página" ao fim do percurso e grava ``registry/reference-map.json``
com página, seção, função e fontes de cada citação.
"""

from __future__ import annotations

import html
import json
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
ARQUIVO = RAIZ / "registry" / "references.csl.json"

# Tipos CSL que recebem tratamento de artigo (o JSON vem do Crossref: journal-article,
# proceedings-article etc. — comparar contra conjunto, não contra uma lista solta).
TIPOS_ARTIGO = {"article", "article-journal", "journal-article",
                "paper-conference", "proceedings-article", "book-chapter"}

CATEGORIAS = {
    "academico": ("Literatura acadêmica", "Academic literature"),
    "relatorio": ("Relatórios e orientações institucionais", "Institutional reports and guidance"),
    "padrao": ("Padrões e especificações abertas", "Open standards and specifications"),
    "fornecedor": ("Documentação de fornecedores", "Vendor documentation"),
}

CATEGORIA_NOTA = {
    "pt": ("Documentação de fornecedor descreve o próprio sistema: sustenta o que aquele produto faz, "
           "não o que agentes em geral são."),
    "en": ("Vendor documentation describes its own system: it supports what that product does, "
           "not what agents in general are."),
}

NB = "\u00a0"

MESES_PT = ("jan.", "fev.", "mar.", "abr.", "mai.", "jun.",
            "jul.", "ago.", "set.", "out.", "nov.", "dez.")


def carregar() -> tuple[list[dict], dict[str, dict]]:
    dados = json.loads(ARQUIVO.read_text(encoding="utf-8"))
    refs = dados["references"]
    return refs, {r["id"]: r for r in refs}


REFS, POR_ID = carregar()


# ---------------------------------------------------------------------------
# autores
# ---------------------------------------------------------------------------

def _sobrenome(r: dict) -> str:
    fam = (r["autores"][0].get("familia") or "").strip()
    return fam or (r.get("editora") or "Anônimo").strip()


def _sem_ponto_duplo(s: str) -> str:
    return s[:-2] + s[-1] if s.endswith("..") else s


def _eh_organizacao(r: dict) -> bool:
    return len(r["autores"]) == 1 and not (r["autores"][0].get("nome") or "").strip()


def _lista_abnt(r: dict) -> str:
    partes = []
    for a in r["autores"]:
        fam = (a.get("familia") or "").strip()
        nom = (a.get("nome") or "").strip()
        if not nom:
            partes.append((r.get("sigla") or r.get("editora") or "ANÔNIMO").upper())
        else:
            partes.append(f"{fam.upper()}, {nom}")
    if r.get("sigla"):
        return r["sigla"].upper()
    if len(partes) > 3:
        return _sem_ponto_duplo(partes[0]) + " et al"
    return "; ".join(partes)


def _lista_apa(r: dict) -> str:
    partes = []
    for a in r["autores"]:
        fam = (a.get("familia") or "").strip()
        nom = (a.get("nome") or "").strip()
        if not nom:
            partes.append(r.get("sigla") or r.get("editora") or "Anônimo")
            continue
        iniciais = " ".join(f"{p[0].upper()}." for p in re.split(r"[\s.]+", nom) if p)
        partes.append(f"{fam}, {iniciais}")
    if len(partes) > 20:
        partes = partes[:19] + ["..."] + partes[-1:]
    if r.get("sigla"):
        return r["sigla"]
    if len(partes) == 1:
        return partes[0]
    return ", ".join(partes[:-1]) + ", & " + partes[-1]


def _ano(r: dict) -> str:
    return str(r["ano"]) if r.get("ano") else ""


def _ordinal(n: str) -> str:
    """2 -> 2nd; 3 -> 3rd; 4 -> 4th; 11 -> 11th."""
    try:
        i = int(str(n).strip())
    except ValueError:
        return str(n)
    if 10 <= i % 100 <= 20:
        suf = "th"
    else:
        suf = {1: "st", 2: "nd", 3: "rd"}.get(i % 10, "th")
    return f"{i}{suf}"


def _edicao(r: dict, lang: str) -> str:
    """Edição numérica vira ordinal em inglês; versões com ponto viram 'versão 3.0'."""
    ed = str(r.get("edicao") or "").strip()
    if not ed:
        return ""
    if "." in ed:                      # versão de obra aberta, não edição comercial
        return f"versão {ed}" if lang == "pt" else f"version {ed}"
    return f"{ed}. ed." if lang == "pt" else f"{_ordinal(ed)} ed."


def _data_acesso(iso: str, lang: str) -> str:
    if not iso:
        return ""
    a, m, d = iso.split("-")
    nb = "\u00a0"
    if lang == "pt":
        return f"{int(d)}{nb}{MESES_PT[int(m) - 1]}{nb}{a}"
    return f"{MESES_PT[int(m) - 1].rstrip('.')}{nb}{int(d)},{nb}{a}"


# ---------------------------------------------------------------------------
# citação no texto
# ---------------------------------------------------------------------------

def _curta(r: dict, lang: str) -> str:
    fams = [(a.get("familia") or "").strip() for a in r["autores"]]
    if r.get("sigla"):                    # organização com sigla publicada
        fams = [r["sigla"]]
    elif not any(fams):
        fams = [(r.get("editora") or "Anônimo").strip()]
    ano = _ano(r) or ("s.d." if lang == "pt" else "n.d.")
    if _eh_organizacao(r):
        return f"{fams[0]}, {ano}"
    if len(fams) == 1:
        return f"{fams[0]}, {ano}"
    if len(fams) == 2:
        junta = "; " if lang == "pt" else " & "
        return f"{fams[0]}{junta}{fams[1]}, {ano}"
    return f"{fams[0]} et al., {ano}"


def citacao(ids: list[str], lang: str) -> str:
    faltando = [i for i in ids if i not in POR_ID]
    if faltando:
        raise KeyError(f"referência inexistente em references.csl.json: {faltando}")
    corpo = "; ".join(_curta(POR_ID[i], lang) for i in ids)
    return f'<span class="cite">({html.escape(corpo)})</span>'


# ---------------------------------------------------------------------------
# entradas completas
# ---------------------------------------------------------------------------

def _link(r: dict) -> str:
    if r.get("doi"):
        return f'https://doi.org/{r["doi"]}'
    return r.get("url", "")


def abnt(r: dict) -> str:
    """Entrada ABNT adaptada para a web (NBR 6023; local omitido quando ausente)."""
    link = _link(r)
    titulo = html.escape(r["titulo"])
    if r.get("subtitulo"):
        titulo += ": " + html.escape(r["subtitulo"])
    autores = html.escape(_lista_abnt(r))
    if not autores.endswith("."):
        autores += "."
    partes: list[str] = [autores]

    if r["tipo"] in TIPOS_ARTIGO:
        partes.append(f"{titulo}.")
        if r.get("veiculo"):
            vol = f", v.{NB}{r['volume']}" if r.get("volume") else ""
            num = f", n.{NB}{r['numero']}" if r.get("numero") else ""
            if r.get("article-number"):
                pag = f", art.{NB}{r['article-number']}"
            elif r.get("paginas"):
                pag = f", p.{NB}{r['paginas'].replace('-', '–')}"
            else:
                pag = ""
            partes.append(f"<em>{html.escape(r['veiculo'])}</em>{vol}{num}{pag}")
    else:
        partes.append(f"<strong>{titulo}</strong>.")
        if _edicao(r, "pt"):
            partes.append(_edicao(r, "pt"))
        ed = (r.get("editora") or "").rstrip(".")
        sigla = (r.get("sigla") or "").lower()
        if ed and ed.lower() != sigla:
            partes.append(html.escape(ed))

    ano = str(r["ano"]) if r.get("ano") else ("s.d." if r.get("veiculo") else "")
    if ano:
        ultimo = partes[-1]
        if (not ultimo.endswith((".", "?", "!")) and r["tipo"] not in TIPOS_ARTIGO
                and not ultimo.startswith("<em>")):
            partes[-1] = ultimo + ","
        partes.append(ano)

    if r.get("tradutor"):
        partes.insert(2 if len(partes) > 2 else 1,
                      f"Tradução de {html.escape(r['tradutor'])}.")
    saida = " ".join(p if p.endswith((".", "?", "!", ",")) else p + "." for p in partes)
    if r.get("preprint"):
        saida += " Preprint."
    if link:
        saida += (f' Disponível em: <a href="{html.escape(link)}" rel="noopener">'
                  f'{html.escape(link)}</a>.')
        if r.get("acesso"):
            saida += f" Acesso em: {_data_acesso(r['acesso'], 'pt')}."
    return saida


def apa(r: dict) -> str:
    """Entrada APA 7."""
    autores = html.escape(_lista_apa(r))
    ano = f"({r['ano']})" if r.get("ano") else "(n.d.)"
    titulo = html.escape(r["titulo"])
    if r.get("subtitulo"):
        titulo += ": " + html.escape(r["subtitulo"])
    link = _link(r)

    if r["tipo"] in TIPOS_ARTIGO:
        texto = f"{autores} {ano}. {titulo}."
    else:
        texto = f"{autores} {ano}. <em>{titulo}</em>."
        if _edicao(r, "en"):
            texto = texto[:-1] + f" ({_edicao(r, 'en')})."
    if r.get("veiculo") == "arXiv":
        return texto + " <em>arXiv</em>." + (f' <a href="{html.escape(link)}" rel="noopener">'
                                            f'{html.escape(link)}</a>' if link else "")
    if r.get("veiculo") and r["tipo"] in TIPOS_ARTIGO:
        vol = f",{NB}{r['volume']}" if r.get("volume") else ""
        num = f"({r['numero']})" if r.get("numero") else ""
        if r.get("article-number"):
            pag = f", Article{NB}{r['article-number']}"
        elif r.get("paginas"):
            pag = f",{NB}{r['paginas'].replace('-', '–')}"
        else:
            pag = ""
        texto += f" <em>{html.escape(r['veiculo'])}</em>{vol}{num}{pag}."
    if link:
        texto += (f' <a href="{html.escape(link)}" rel="noopener">'
                  f'{html.escape(link)}</a>')
    return texto


def nota_html(r: dict, lang: str) -> str:
    """Nota metodológica da entrada, com identificadores arXiv transformados em link."""
    nota = (r.get("nota") or "").strip()
    if not nota:
        return ""
    nota = html.escape(nota)
    nota = re.sub(r"arXiv:(\d{4}\.\d{4,5})",
                  r'<a href="https://arxiv.org/abs/\1" rel="noopener">arXiv:\1</a>', nota)
    return nota


def entrada(r: dict, lang: str) -> str:
    return abnt(r) if lang == "pt" else apa(r)


# ---------------------------------------------------------------------------
# expansão das marcas nas páginas
# ---------------------------------------------------------------------------

MARCA = re.compile(r"\[\[cite:([^\]]+)\]\]")
HEADING = re.compile(r"<h2[^>]*>(.*?)</h2>", re.S)


def expandir(texto: str, lang: str) -> tuple[str, list[dict]]:
    """Troca ``[[cite:id1,id2|função]]`` por citação autor–data.

    Devolve o HTML e a lista de usos (seção, função, ids), na ordem em que aparecem.
    """
    usos: list[dict] = []
    saida: list[str] = []
    pos = 0
    secao = "Abertura" if lang == "pt" else "Opening"
    eventos = [(m.start(), "h", m) for m in HEADING.finditer(texto)]
    eventos += [(m.start(), "c", m) for m in MARCA.finditer(texto)]
    for _, tipo, m in sorted(eventos, key=lambda x: x[0]):
        if tipo == "h":
            secao = re.sub(r"<[^>]+>", "", m.group(1)).strip()
        else:
            bruto = m.group(1)
            ids_txt, _, funcao = bruto.partition("|")
            ids = [i.strip() for i in ids_txt.split(",") if i.strip()]
            usos.append({"secao": secao, "funcao": funcao.strip(), "fontes": ids})
            saida.append(texto[pos:m.start()])
            saida.append(citacao(ids, lang))
            pos = m.end()
    saida.append(texto[pos:])
    return "".join(saida), usos


def _ordenar(refs: list[dict]) -> list[dict]:
    return sorted(refs, key=lambda r: (_sobrenome(r).lower(), _ano(r)))


def fontes_desta_pagina(usos: list[dict], lang: str, href: str = "bibliografia.html") -> str:
    """Bloco de fontes ao fim de cada página: só o que aquela página citou."""
    vistos: list[str] = []
    for u in usos:
        for i in u["fontes"]:
            if i not in vistos:
                vistos.append(i)
    if not vistos:
        return ""
    refs = _ordenar([POR_ID[i] for i in vistos])
    itens = "".join(f"<li>{entrada(r, lang)}</li>" for r in refs)
    titulo = "Fontes desta página" if lang == "pt" else "Sources for this page"
    nota = ("Referências conferidas em 4 de dezembro de 2026. As entradas completas, com o que "
            "cada fonte sustenta, estão na <a href=\"{href}\">bibliografia</a>."
            if lang == "pt" else
            "References checked on 4 December 2026. Full entries, with what each source supports, "
            "are in the <a href=\"{href}\">bibliography</a>.")
    nota = nota.replace("{href}", html.escape(href, quote=True))
    return (f'<section class="fontes" aria-labelledby="fontes-h">'
            f'<h2 class="sec-h" id="fontes-h">{titulo}</h2>'
            f'<ul class="fontes-lista">{itens}</ul>'
            f'<p class="fontes-nota">{nota}</p></section>')


def mapa(paginas: dict[str, list[dict]]) -> dict:
    """Serializa o mapa página → seção → função → fontes."""
    out = []
    for chave, usos in paginas.items():
        pagina, _, idioma = chave.partition(":")
        for i, u in enumerate(usos, start=1):
            out.append({"pagina": pagina, "idioma": idioma, "ordem": i, "secao": u["secao"],
                        "funcao": u["funcao"], "fontes": u["fontes"]})
    return {"gerado_em": "2026-12-04", "paginas": out}


def por_categoria(lang: str) -> list[tuple[str, list[dict]]]:
    """Agrupa para a página de bibliografia, na ordem das categorias."""
    blocos = []
    for chave in ("academico", "relatorio", "padrao", "fornecedor"):
        refs = [r for r in REFS if r["categoria"] == chave]
        if refs:
            blocos.append((CATEGORIAS[chave][0 if lang == "pt" else 1], _ordenar(refs)))
    return blocos
