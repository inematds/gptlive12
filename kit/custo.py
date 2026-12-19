"""Calculadora de custo de uma sessão (ou de muitas) do GPT-Live-1.2.

Conta separado o que a OpenAI cobra separado: o tempo de sessão (áudio, vídeo, standby)
e o backend (modelo que raciocina e usa ferramentas), que NÃO está nos 7 centavos.
"""
from dataclasses import dataclass

from .precos import BACKEND, LIVE


@dataclass
class Sessao:
    min_video: float = 0.0      # minutos ativos com a câmera ou a tela ligada
    min_audio: float = 0.0      # minutos ativos só com áudio
    min_standby: float = 0.0    # minutos em standby (inferência pausada)
    backend: str = ""           # "" = sem backend
    tokens_entrada: int = 0     # por sessão, no backend
    tokens_saida: int = 0       # por sessão, no backend
    sessoes: int = 1
    modelo: str = "gpt-live-1.2"


def calcular(s: Sessao) -> dict:
    if s.modelo not in LIVE:
        raise ValueError(f"modelo desconhecido: {s.modelo}")
    for nome, v in (("min_video", s.min_video), ("min_audio", s.min_audio),
                    ("min_standby", s.min_standby), ("tokens_entrada", s.tokens_entrada),
                    ("tokens_saida", s.tokens_saida)):
        if v < 0:
            raise ValueError(f"{nome} não pode ser negativo")
    if s.sessoes < 1:
        raise ValueError("sessoes precisa ser 1 ou mais")
    p = LIVE[s.modelo]
    live = s.min_video * p["video"] + s.min_audio * p["audio"] + s.min_standby * p["standby"]
    back = 0.0
    if s.backend:
        if s.backend not in BACKEND:
            raise ValueError(f"backend desconhecido: {s.backend} (use um de {', '.join(BACKEND)})")
        b = BACKEND[s.backend]
        back = s.tokens_entrada / 1e6 * b["entrada"] + s.tokens_saida / 1e6 * b["saida"]
    minutos = s.min_video + s.min_audio + s.min_standby
    um = live + back
    return {
        "minutos_por_sessao": minutos,
        "live_por_sessao": live,
        "backend_por_sessao": back,
        "total_por_sessao": um,
        "sessoes": s.sessoes,
        "total": um * s.sessoes,
        "por_hora_equivalente": (um / minutos * 60) if minutos else 0.0,
    }


# Cenários prontos (ideias de uso; os minutos são exemplo, troque pelos seus).
CENARIOS = {
    "treino": ("Personal trainer: 1 h de câmera ligada, sem backend",
               Sessao(min_video=60)),
    "violao": ("Aula de violão: 30 min de vídeo + 10 min só conversa",
               Sessao(min_video=30, min_audio=10)),
    "conserto": ("Conserto em casa: 20 min de vídeo, backend luna consulta o manual",
                 Sessao(min_video=20, backend="gpt-6-luna", tokens_entrada=40_000, tokens_saida=4_000)),
    "suporte": ("Suporte por vídeo: 1.000 chamadas de 5 min, backend luna",
                Sessao(min_video=5, backend="gpt-6-luna", tokens_entrada=20_000, tokens_saida=2_000, sessoes=1000)),
    "plantao": ("Plantão: 10 min, 4 min de vídeo ativo e 6 min em standby",
                Sessao(min_video=4, min_standby=6)),
    "entrevista": ("Treino de entrevista: 45 min só áudio, backend sol avalia no fim",
                   Sessao(min_audio=45, backend="gpt-6.2-sol", tokens_entrada=60_000, tokens_saida=6_000)),
}


def usd(v: float) -> str:
    """US$ com vírgula, como se escreve em português (4 casas abaixo de 1 centavo)."""
    casas = 4 if 0 < abs(v) < 0.01 else 2
    t = f"{v:,.{casas}f}"
    return "US$ " + t.replace(",", "X").replace(".", ",").replace("X", ".")


def formatar(r: dict, titulo: str = "") -> str:
    linhas = []
    if titulo:
        linhas.append(titulo)
    linhas.append(f"  minutos por sessão : {r['minutos_por_sessao']:g}")
    linhas.append(f"  sessão (live)      : {usd(r['live_por_sessao'])}")
    linhas.append(f"  backend            : {usd(r['backend_por_sessao'])}")
    linhas.append(f"  total por sessão   : {usd(r['total_por_sessao'])}")
    if r["sessoes"] > 1:
        linhas.append(f"  × {r['sessoes']} sessões      : {usd(r['total'])}")
    linhas.append(f"  equivale por hora  : {usd(r['por_hora_equivalente'])}")
    return "\n".join(linhas)
