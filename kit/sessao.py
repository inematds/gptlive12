"""Monta o objeto `session` para POST /v1/live/sessions a partir de uma receita.

Campos conforme o guia oficial (19/12/2026): model, instructions, speech_eagerness,
audio.output.voice (padrão marin) e delegation (responses ou client).
O kit só monta e confere o JSON; quem chama a API é o seu servidor (exemplos/app-web).
"""
import json

from .receitas import receita, texto

MODELO = "gpt-live-1.2"
EAGERNESS = ("low", "medium", "high")
BACKENDS_RESPONSES = ("gpt-6-luna", "gpt-6.1-terra", "gpt-6-sol", "gpt-6.2-sol", "gpt-6.3-astra")

BACKEND_INSTRUCOES = {
    "pt": "Responda curto, para ser falado. Use web_search quando precisar de fato atual. Se não tiver certeza, diga.",
    "en": "Answer briefly, to be spoken. Use web_search when you need current facts. If you are not sure, say so.",
    "es": "Responde breve, para ser hablado. Usa web_search cuando necesites datos actuales. Si no estás seguro, dilo.",
}


def montar(nome: str, lingua: str = "pt", voz: str = "", eagerness: str = "",
           backend: str = "auto", web: bool = True) -> dict:
    r = receita(nome)
    eag = eagerness or r["eagerness"]
    if eag not in EAGERNESS:
        raise ValueError(f"speech_eagerness: use low, medium ou high (veio {eag})")
    s = {"model": MODELO, "instructions": texto(nome, lingua), "speech_eagerness": eag}
    if voz:
        s["audio"] = {"output": {"voice": voz}}
    if backend == "auto":
        backend = "gpt-6-luna" if r.get("delegar") else ""
    if backend == "client":
        s["delegation"] = {"type": "client"}
    elif backend:
        if backend not in BACKENDS_RESPONSES:
            raise ValueError(f"backend: use {', '.join(BACKENDS_RESPONSES)}, client ou nada")
        resp = {"model": backend, "instructions": BACKEND_INSTRUCOES[lingua]}
        if web:
            resp["tools"] = [{"type": "web_search"}]
            resp["tool_choice"] = "auto"
        s["delegation"] = {"type": "responses", "responses": resp}
    return s


def validar(s: dict) -> list:
    """Erros de forma no objeto session (lista vazia = ok)."""
    erros = []
    if s.get("model") != MODELO:
        erros.append(f"model deve ser {MODELO} para ter vídeo")
    if not str(s.get("instructions", "")).strip():
        erros.append("instructions vazio")
    if s.get("speech_eagerness", "medium") not in EAGERNESS:
        erros.append("speech_eagerness inválido")
    d = s.get("delegation")
    if d is not None:
        if d.get("type") not in ("responses", "client"):
            erros.append("delegation.type deve ser responses ou client")
        if d.get("type") == "responses" and not d.get("responses", {}).get("model"):
            erros.append("delegation.responses.model faltando")
    if "session.start" in json.dumps(s):
        erros.append("não mande session.start: o POST já inicia a sessão")
    return erros
