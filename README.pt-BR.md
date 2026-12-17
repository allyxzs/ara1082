<p align="center"><img src="assets/demo.gif" alt="Demo do ARA 1082" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="Logo do ARA 1082" width="120"></p>

# ARA 1082 — Atlas de Prédios

**Seus prédios mapeados por bairro — idade, uso e estado num olhar, só na sua máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1082/actions/workflows/ci.yml/badge.svg)

## O que faz

O ARA 1082 mapeia dados e lugares de prédios: você cadastra cada prédio com nome, bairro, ano de construção, uso, estado (1–5) e andares, e o atlas agrega tudo por bairro — quantidade, idade média (ano de referência fixo 2026), estado médio, total de andares — além das distribuições por uso e estado e dos destaques (mais antigo, pior estado, mais alto).

- Blocos por bairro com skyline: altura da barra = andares, cor = estado, filtro por uso ou estado
- Clique em qualquer prédio para ver a ficha completa
- Gráfico gerado pelo próprio código (prédios por bairro + idade média)
- Interface trilíngue EN (padrão) / PT / ES com preferência salva
- CLI + API JSON local, demo determinística offline com dados fictícios

## Interface

![ARA 1082](assets/print.png)

## Gráfico gerado pelo próprio código

![gráfico](assets/grafico.svg)

## Como rodar

Sem dependências externas. Python 3, só biblioteca padrão.

```bash
./bin/ara1082 demo
./bin/ara1082 demo --lang pt        # também: --lang es
./bin/ara1082 atlas exemplo/predios.json
./bin/ara1082 grafico assets/grafico.svg
./bin/ara1082 serve   # http://127.0.0.1:10820
./bin/ara1082 --version
make check
```

## Demo determinística

```text
ARA 1082 — Atlas de Prédios (demo, ano de referência 2026)
- Casa de Pedra            Alto da Serra  1910  cultural     2/5   2 floors  age 116
- Edifício Aurora          Centro         1962  residential  3/5  14 floors  age 64
- Torre Mirante            Alto da Serra  2020  office       5/5  32 floors  age 6
13 prédios · 4 bairros · idade média 55.1 anos · estado médio 3.15/5 · 138 andares
Mais antigo: Casa de Pedra (1910, 116 anos, Alto da Serra)
Pior estado: Armazém 9 (1/5, 1948, Porto Velho)
Mais alto: Torre Mirante (32 andares, Alto da Serra)
```

## Exemplo de entrada

Veja [`exemplo/predios.json`](exemplo/predios.json) — dados fictícios e fixos (13 prédios, 4 bairros inventados, ano de referência 2026), totalmente offline. Cada prédio: `{"name", "neighborhood", "year", "use", "condition", "floors"}`, com `use` entre `residential`, `commercial`, `office`, `cultural`, `industrial`, `public` e `condition` de 1 (crítico) a 5 (excelente).

## API local

| Método | Rota | Descrição |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1082","porta":10820}` |
| GET | `/api/demo` | atlas da demo determinística |
| POST | `/api/atlas` | analisa `{"buildings":[...]}` |

## Testes

```bash
make test
make check   # testes + diff byte a byte do gráfico + demo + exemplo
```

Os testes cobrem os agregados do núcleo, filtros, erros de validação, determinismo do gráfico e a página/READMEs trilíngues (chaves EN/PT/ES equivalentes, READMEs linkados).

## Privacidade

Roda só em `127.0.0.1:10820`, offline, sem telemetria, sem CDN e sem nuvem. Os dados dos seus prédios nunca saem da sua máquina. A interface é trilíngue (EN padrão, PT, ES) com a preferência salva em `localStorage`.

## Limites honestos

É um atlas local dos prédios que você fornece; a demo usa prédios e bairros fictícios. **Não** é cadastro oficial e não substitui registros municipais, documentos do imóvel, vistorias nem avaliações de engenharia. As idades usam o ano de referência fixo 2026 para os resultados serem reproduzíveis.

## Licença

MIT © 2026 allyxzs. Veja [LICENSE](LICENSE).
