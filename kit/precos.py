"""Tabela de preços oficial do GPT-Live-1.2 e dos modelos de backend.

Fonte: https://developers.openai.com/api/docs/pricing (consultada em 19/12/2026).
Preço muda: confira a página antes de fechar um orçamento e troque aqui.
"""

CONSULTADO_EM = "19/12/2026"
FONTE = "https://developers.openai.com/api/docs/pricing"

# US$ por minuto de sessão, cobrado por segundo.
LIVE = {
    "gpt-live-1.2": {
        "audio": 0.05,     # ativo, só áudio
        "video": 0.07,     # ativo com vídeo (0,05 áudio + 0,02 vídeo)
        "standby": 0.02,   # inferência pausada (sessão WebRTC configurada para standby)
    }
}

# US$ por 1 milhão de tokens, faixa "short" (contexto curto), tabela STANDARD
# (não a Batch, que é processamento em lote e custa a metade: não vale para conversa ao vivo).
BACKEND = {
    "gpt-6-luna": {"entrada": 0.10, "saida": 0.50},
    "gpt-6.1-terra": {"entrada": 1.00, "saida": 5.00},
    "gpt-6-sol": {"entrada": 2.00, "saida": 10.00},
    "gpt-6.2-sol": {"entrada": 2.00, "saida": 10.00},
    "gpt-6.3-astra": {"entrada": 8.00, "saida": 40.00},
}

# Ao criar a sessão WebRTC, 15 s de voz são cobrados na inicialização e creditados
# depois que a sessão começa a rodar: não é um custo extra (guia oficial de custos).
INICIALIZACAO_S = 15
