<p align="center"><img src="assets/demo.gif" alt="Demo de ARA 1082" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="Logo de ARA 1082" width="120"></p>

# ARA 1082 — Atlas de Edificios

**Tus edificios mapeados por barrio — edad, uso y estado de un vistazo, solo en tu máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1082/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 1082 mapea datos y lugares de edificios: registras cada edificio con nombre, barrio, año de construcción, uso, estado (1–5) y plantas, y el atlas agrega todo por barrio — cantidad, edad media (año de referencia fijo 2026), estado medio, total de plantas — además de las distribuciones por uso y estado y los destacados (más antiguo, peor estado, más alto).

- Bloques por barrio con skyline: altura de la barra = plantas, color = estado, filtro por uso o estado
- Haz clic en cualquier edificio para ver su ficha completa
- Gráfico generado por el propio código (edificios por barrio + edad media)
- Interfaz trilingüe EN (predeterminado) / PT / ES con preferencia guardada
- CLI + API JSON local, demo determinista sin conexión con datos ficticios

## Interfaz

![ARA 1082](assets/print.png)

## Gráfico generado por el propio código

![gráfico](assets/grafico.svg)

## Cómo ejecutar

Sin dependencias externas. Python 3, solo biblioteca estándar.

```bash
./bin/ara1082 demo
./bin/ara1082 demo --lang es        # también: --lang pt
./bin/ara1082 atlas exemplo/predios.json
./bin/ara1082 grafico assets/grafico.svg
./bin/ara1082 serve   # http://127.0.0.1:10820
./bin/ara1082 --version
make check
```

## Demo determinista

```text
ARA 1082 — Atlas de Edificios (demo, año de referencia 2026)
- Casa de Pedra            Alto da Serra  1910  cultural     2/5   2 floors  age 116
- Edifício Aurora          Centro         1962  residential  3/5  14 floors  age 64
- Torre Mirante            Alto da Serra  2020  office       5/5  32 floors  age 6
13 edificios · 4 barrios · edad media 55.1 años · estado medio 3.15/5 · 138 plantas
Más antiguo: Casa de Pedra (1910, 116 años, Alto da Serra)
Peor estado: Armazém 9 (1/5, 1948, Porto Velho)
Más alto: Torre Mirante (32 plantas, Alto da Serra)
```

## Ejemplo de entrada

Mira [`exemplo/predios.json`](exemplo/predios.json) — datos ficticios y fijos (13 edificios, 4 barrios inventados, año de referencia 2026), totalmente sin conexión. Cada edificio: `{"name", "neighborhood", "year", "use", "condition", "floors"}`, con `use` entre `residential`, `commercial`, `office`, `cultural`, `industrial`, `public` y `condition` de 1 (crítico) a 5 (excelente).

## API local

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1082","porta":10820}` |
| GET | `/api/demo` | atlas de la demo determinista |
| POST | `/api/atlas` | analiza `{"buildings":[...]}` |

## Pruebas

```bash
make test
make check   # pruebas + diff byte a byte del gráfico + demo + ejemplo
```

Las pruebas cubren los agregados del núcleo, filtros, errores de validación, determinismo del gráfico y la página/READMEs trilingües (claves EN/PT/ES equivalentes, READMEs enlazados).

## Privacidad

Funciona solo en `127.0.0.1:10820`, sin conexión, sin telemetría, sin CDN y sin nube. Los datos de tus edificios nunca salen de tu máquina. La interfaz es trilingüe (EN predeterminado, PT, ES) con la preferencia guardada en `localStorage`.

## Límites honestos

Es un atlas local de los edificios que aportas; la demo usa edificios y barrios ficticios. **No** es un registro oficial y no sustituye los registros municipales, los documentos del inmueble, las inspecciones ni las evaluaciones de ingeniería. Las edades usan el año de referencia fijo 2026 para que los resultados sean reproducibles.

## Licencia

MIT © 2026 allyxzs. Mira [LICENSE](LICENSE).
