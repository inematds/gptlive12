// Servidor mínimo do exemplo gptlive12: serve index.html e troca a oferta WebRTC do navegador
// por uma sessão do GPT-Live-1.2 (POST /v1/live/sessions pelo SDK oficial, client.live.create).
// Escrito por nós a partir do guia oficial de WebRTC (19/12/2026). NÃO foi rodado contra a API aqui.
//
// Uso:
//   python3 -m kit sessao treino --saida exemplos/app-web/sessao.json   (na raiz do kit)
//   cd exemplos/app-web && npm install && OPENAI_API_KEY=... node server.mjs
//   abra http://localhost:3000
import express from "express";
import OpenAI from "openai";
import { readFile } from "node:fs/promises";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const aqui = dirname(fileURLToPath(import.meta.url));
const porta = Number(process.env.PORT || 3000);
const origem = `http://localhost:${porta}`;
const client = new OpenAI({ maxRetries: 0 });
const app = express();

// O objeto `session` sai do kit (python3 -m kit sessao <receita> --saida sessao.json).
async function lerSessao() {
  const s = JSON.parse(await readFile(join(aqui, "sessao.json"), "utf8"));
  if (s.model !== "gpt-live-1.2") throw new Error("sessao.json: model precisa ser gpt-live-1.2");
  return s;
}

app.use(express.json({ limit: "64kb" }));
app.get("/", async (_req, res) => res.type("html").send(await readFile(join(aqui, "index.html"), "utf8")));

// Só para teste local. Antes de abrir para outras pessoas: login, limite de uso e HTTPS.
app.post("/api/session", async (req, res) => {
  if (req.headers.origin !== origem) return res.status(403).json({ error: "origem inesperada" });
  if (typeof req.body?.sdp !== "string" || !req.body.sdp.trim()) return res.status(400).json({ error: "falta a oferta SDP" });
  if (!process.env.OPENAI_API_KEY) return res.status(503).json({ error: "defina OPENAI_API_KEY no servidor" });
  try {
    const session = await lerSessao();
    const result = await client.live.create({ session, transport: { type: "webrtc", sdp: req.body.sdp } });
    res.status(201).json(result); // traz session.id e transport.sdp (a resposta SDP)
  } catch (e) {
    console.error("falha ao criar a sessão", e?.status ?? e?.message);
    res.status(e?.status ?? 502).json({ error: "falha ao criar a sessão" });
  }
});

app.listen(porta, "127.0.0.1", () => console.log(`Abra ${origem}`));
