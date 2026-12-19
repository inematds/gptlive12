"""python3 -m kit <comando>

  custo      calcula o custo de uma sessão ou de um cenário pronto
  receitas   lista as receitas de uso
  receita    mostra uma receita (prompt, câmera, cuidado) em pt, en ou es
  sessao     gera o JSON `session` de uma receita para POST /v1/live/sessions
  conferir   dá nota 0–5 a um prompt de sessão ao vivo (texto ou arquivo)
"""
import argparse
import json
import sys
from pathlib import Path

from . import VERSAO, conferir as conf, custo, sessao
from .precos import CONSULTADO_EM, FONTE
from .receitas import LINGUAS, RECEITAS


def cmd_custo(a):
    if a.cenario:
        if a.cenario == "todos":
            for k, (titulo, s) in custo.CENARIOS.items():
                print(custo.formatar(custo.calcular(s), f"[{k}] {titulo}"))
                print()
        else:
            if a.cenario not in custo.CENARIOS:
                sys.exit(f"cenário desconhecido: {a.cenario} (use {', '.join(custo.CENARIOS)} ou todos)")
            titulo, s = custo.CENARIOS[a.cenario]
            print(custo.formatar(custo.calcular(s), f"[{a.cenario}] {titulo}"))
    else:
        s = custo.Sessao(min_video=a.video, min_audio=a.audio, min_standby=a.standby,
                         backend=a.backend, tokens_entrada=a.tokens_entrada,
                         tokens_saida=a.tokens_saida, sessoes=a.sessoes)
        try:
            r = custo.calcular(s)
        except ValueError as e:
            sys.exit(f"erro: {e}")
        print(custo.formatar(r))
        if a.humano:
            h = r["minutos_por_sessao"] / 60 * a.humano
            print(f"  humano no mesmo tempo: {custo.usd(h)} (a US$ {a.humano:g}/h que você informou)")
    print(f"\npreços de {FONTE} (consultados em {CONSULTADO_EM}); cobrança por segundo; backend é à parte")


def cmd_receitas(a):
    for k, r in RECEITAS.items():
        print(f"{k:<12} {r['nome'][a.lingua]:<34} vídeo={'sim' if r['video'] else 'não'} eagerness={r['eagerness']}")


def cmd_receita(a):
    if a.nome not in RECEITAS:
        sys.exit(f"receita desconhecida: {a.nome} (use {', '.join(RECEITAS)})")
    r, L = RECEITAS[a.nome], a.lingua
    print(f"# {r['nome'][L]}\n")
    print(r["instrucoes"][L] + "\n")
    print(f"câmera : {r['camera'][L]}")
    print(f"cuidado: {r['cuidado'][L]}")
    if r.get("delegar"):
        print(f"backend: {r['delegar'][L]}")
    print(f"speech_eagerness: {r['eagerness']} · vídeo: {'sim' if r['video'] else 'não'}")


def cmd_sessao(a):
    try:
        s = sessao.montar(a.nome, a.lingua, voz=a.voz, eagerness=a.eagerness, backend=a.backend)
    except (KeyError, ValueError) as e:
        sys.exit(f"erro: {e}")
    erros = sessao.validar(s)
    txt = json.dumps(s, ensure_ascii=False, indent=2)
    if a.saida:
        Path(a.saida).write_text(txt + "\n", encoding="utf-8")
        print(f"gravado: {a.saida}")
    else:
        print(txt)
    if erros:
        sys.exit("erros: " + "; ".join(erros))


def cmd_conferir(a):
    t = a.texto
    p = Path(t)
    if len(t) < 300 and p.is_file():
        t = p.read_text(encoding="utf-8")
    r = conf.conferir(t)
    print(json.dumps(r, ensure_ascii=False, indent=2) if a.json else conf.formatar(r))


def main(argv=None):
    ap = argparse.ArgumentParser(prog="python3 -m kit", description=f"gptlive12 {VERSAO}")
    sub = ap.add_subparsers(dest="cmd", required=True)

    c = sub.add_parser("custo", help="custo de uma sessão")
    c.add_argument("--cenario", help=f"{', '.join(custo.CENARIOS)} ou todos")
    c.add_argument("--video", type=float, default=0, help="minutos ativos com vídeo")
    c.add_argument("--audio", type=float, default=0, help="minutos ativos só áudio")
    c.add_argument("--standby", type=float, default=0, help="minutos em standby")
    c.add_argument("--backend", default="", help="gpt-6-luna, gpt-6.1-terra, gpt-6-sol, gpt-6.2-sol, gpt-6.3-astra")
    c.add_argument("--tokens-entrada", type=int, default=0)
    c.add_argument("--tokens-saida", type=int, default=0)
    c.add_argument("--sessoes", type=int, default=1)
    c.add_argument("--humano", type=float, default=0, help="US$ por hora de um profissional, para comparar")
    c.set_defaults(f=cmd_custo)

    r = sub.add_parser("receitas", help="lista as receitas")
    r.add_argument("--lingua", choices=LINGUAS, default="pt")
    r.set_defaults(f=cmd_receitas)

    r1 = sub.add_parser("receita", help="mostra uma receita")
    r1.add_argument("nome")
    r1.add_argument("--lingua", choices=LINGUAS, default="pt")
    r1.set_defaults(f=cmd_receita)

    s = sub.add_parser("sessao", help="JSON da sessão de uma receita")
    s.add_argument("nome")
    s.add_argument("--lingua", choices=LINGUAS, default="pt")
    s.add_argument("--voz", default="", help="ex.: marin (padrão da API), lino, senda")
    s.add_argument("--eagerness", default="", choices=["", "low", "medium", "high"])
    s.add_argument("--backend", default="auto", help="auto, gpt-6-luna…, client ou '' (sem)")
    s.add_argument("--saida", default="", help="arquivo .json")
    s.set_defaults(f=cmd_sessao)

    k = sub.add_parser("conferir", help="nota 0–5 de um prompt de sessão")
    k.add_argument("texto", help="o texto ou o caminho de um arquivo")
    k.add_argument("--json", action="store_true")
    k.set_defaults(f=cmd_conferir)

    a = ap.parse_args(argv)
    a.f(a)


if __name__ == "__main__":
    main()
