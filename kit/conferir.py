"""Conferidor do prompt de uma sessão ao vivo (session.instructions), em PT, EN e ES.

Dá nota de 0 a 5. Cada ponto é uma coisa que muda o comportamento de um modelo que
ouve, fala e vê ao mesmo tempo:
  1. papel     — quem ele é ("você é meu personal trainer")
  2. corte     — quando te interromper ("me interrompa na hora se…")
  3. vez       — quando ficar quieto e esperar ("espere eu terminar")
  4. ver       — o que fazer quando não enxerga ("peça para aproximar")
  5. honesto   — o que nunca afirmar sem ver / o que conferir ("nunca diga que…")
Avisa também se o texto passou de 180 palavras (o guia oficial pede o prompt da conversa
curto; procedimento longo vai para o backend) e se fala em backend.
É por palavras: serve para não esquecer um ponto, não prova que o prompt é bom.
"""
import re
import unicodedata

LIMITE_PALAVRAS = 180


def _normal(t: str) -> str:
    t = unicodedata.normalize("NFKD", t.lower())
    t = "".join(c for c in t if not unicodedata.combining(c))
    return t.replace("’", "'")


PONTOS = [
    ("papel", "diga quem ele é: 'Você é meu personal trainer.'",
     r"\bvoce (e|sera)\b|\bseja (meu|minha|o|a|um|uma)\b|\batue como\b|\bfaca o papel\b"
     r"|\byou are\b|\byou're\b|\bact as\b|\bplay the role\b"
     r"|\beres\b|\bseras\b|\bactua como\b|\bhaz el papel\b"),
    ("corte", "diga quando interromper: 'Se eu errar, me interrompa na hora.'",
     r"interromp|\bme pare\b|\bpare-me\b|mande parar|\bna hora\b|imediatamente|de imediato"
     r"|\bstop me\b|interrupt|immediately|right away"
     r"|detenme|\bparame\b|interrump|de inmediato|inmediatamente"),
    ("vez", "diga quando esperar: 'Espere eu terminar antes de falar.'",
     r"silencio|\bespere\b|\baguarde\b|deixe (eu|me) terminar|ate eu (dizer|terminar)"
     r"|\bsilent\b|\bquiet\b|\bwait\b|let me finish|until i say"
     r"|\bespera\b|dejame terminar|hasta que (diga|termine)"),
    ("ver", "diga o que fazer sem enxergar: 'Se não conseguir ver, peça para eu aproximar.'",
     r"nao (consegue|conseguir|der para|da para) (ver|ler|enxergar)|aproxim|angulo|mais perto|nao enxerg"
     r"|can'?t (see|read)|cannot (see|read)|\bcloser\b|\bangle\b|out of frame"
     r"|no (ves|puedes ver|puedes leer|se ve)|acerc|angulo|fuera del cuadro"),
    ("honesto", "diga o que nunca afirmar: 'Nunca diga que deu certo sem ver.'",
     r"\bnunca (diga|invente|confirme|conte|afirme)|\bjamais\b|nao (diga|confirme|invente|afirme)|\bconfira\b|conferir|peca para eu confirmar"
     r"|\bnever (say|count|make up|confirm|claim)|do not (say|confirm|claim)|don'?t (say|confirm|claim)|double-check|\bverify\b"
     r"|\bnunca (digas|inventes|cuentes|confirmes|afirmes)|no (digas|confirmes|afirmes)|verifi"),
]

BACKEND = r"backend|delegu|consulte o|look up|delegat|consulta el"


def conferir(texto: str) -> dict:
    n = _normal(texto)
    pontos = []
    for nome, dica, regex in PONTOS:
        pontos.append({"ponto": nome, "ok": bool(re.search(regex, n)), "dica": dica})
    palavras = len(re.findall(r"\w+", texto))
    avisos = []
    if palavras > LIMITE_PALAVRAS:
        avisos.append(f"longo ({palavras} palavras): deixe o papel e as regras aqui e mova o procedimento para o backend")
    if not texto.strip():
        avisos.append("texto vazio")
    return {
        "nota": sum(p["ok"] for p in pontos),
        "de": len(PONTOS),
        "pontos": pontos,
        "palavras": palavras,
        "fala_de_backend": bool(re.search(BACKEND, n)),
        "avisos": avisos,
    }


def formatar(r: dict) -> str:
    linhas = [f"nota {r['nota']}/{r['de']} · {r['palavras']} palavras"]
    for p in r["pontos"]:
        linhas.append(f"  {'OK   ' if p['ok'] else 'FALTA'} {p['ponto']:<8}" + ("" if p["ok"] else f" — {p['dica']}"))
    if r["fala_de_backend"]:
        linhas.append("  info  fala de backend: lembre de configurar a delegação na sessão")
    for a in r["avisos"]:
        linhas.append(f"  aviso {a}")
    return "\n".join(linhas)
