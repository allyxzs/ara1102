<p align="center"><img src="assets/demo.gif" alt="Demo do ARA 1102" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="Logo do ARA 1102" width="120"></p>

# ARA 1102 — Diário de Sono Saudável

**Um caderno noturno azul-petróleo para o seu sono: cada noite registrada, duração, regularidade e evolução à vista — só na sua máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1102/actions/workflows/ci.yml/badge.svg)

## O que faz

O ARA 1102 é um diário de sono local e privado. Você registra cada noite — data, hora de dormir, hora de acordar, qualidade autoavaliada (1–5), sintomas e observações — e ele calcula a duração do sono (atravessando a meia-noite), duração média e mediana, um índice de regularidade a partir da variação dos horários de dormir/acordar, a tendência/evolução entre a primeira e a segunda metade do diário, as noites abaixo da sua meta pessoal, sua sequência na meta, melhor/pior noite e um resumo de sintomas.

- Interface de caderno noturno: linha do tempo de noites em barras menta (âmbar abaixo da meta), páginas clicáveis, etiquetas de sintomas
- Registre uma nova noite direto na página, ou cole o JSON do diário e analise localmente
- Gráfico de duração gerado pelo próprio código
- Interface trilíngue EN (padrão) / PT / ES com preferência salva
- CLI + API JSON local, demo determinística offline

## Interface

![ARA 1102](assets/print.png)

## Gráfico gerado pelo próprio código

![gráfico](assets/grafico.svg)

## Como rodar

Sem dependências externas. (Python 3, só biblioteca padrão)

```bash
./bin/ara1102 demo
./bin/ara1102 diario exemplo/noites.json
./bin/ara1102 grafico assets/grafico.svg
./bin/ara1102 serve   # http://127.0.0.1:11020
make check
```

A CLI também aceita `--lang en|pt|es` e `--goal <horas>` (meta pessoal de sono, padrão 8).

## Demo determinística

```text
ARA 1102 — Diário de Sono Saudável (demo, 2026-12-17)
- 2026-12-03  00:40->06:20   5.67 h  q2! woke at night, morning headache
- 2026-12-10  23:30->07:00    7.5 h  q4!
- 2026-12-16  23:00->07:20   8.33 h  q5
14 noites · média 7.26 h · regularidade 77/100 · tendência +76.4 min · 11 abaixo da meta (8 h) · qualidade média 3.86/5
sintomas: woke at night ×3, dry mouth ×2, snoring ×2, morning headache ×1
```

## Exemplo de entrada

Veja [`exemplo/`](exemplo/) — dados fictícios e fixos (data de referência 2026-12-17), totalmente offline. Cada registro tem `date`, `bedtime`, `wake`, `quality` (1–5), `symptoms` (lista) e `notes`; `goal_hours` é opcional.

## API local

| Método | Rota | Descrição |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1102","porta":11020}` |
| GET | `/api/demo` | resumo determinístico do diário demo |
| POST | `/api/diario` | analisa `{"entries":[...],"goal_hours":8}` |

## Testes

```bash
make test
make check   # testes + diff byte a byte do gráfico + demo + exemplo
```

## Privacidade

Roda só em `127.0.0.1`, offline, sem telemetria, sem CDN e sem nuvem. Seu diário nunca sai da sua máquina. A interface é trilíngue (EN padrão, PT, ES) com a preferência salva em `localStorage`.

## Limites honestos

Este diário apenas organiza o que você registra. Ele não diagnostica distúrbios do sono e não substitui um profissional de saúde. Os sintomas registrados aqui são registros pessoais, não uma avaliação clínica. Se os problemas de sono persistirem, o ronco for alto ou a sonolência diurna afetar sua vida, procure um médico.

## Licença

MIT © 2026 allyxzs. Veja [LICENSE](LICENSE).
