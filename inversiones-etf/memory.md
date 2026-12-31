# memory.md — Agente de alertas de inversiones (ETFs) de Alejo

Memoria del agente que vigila el portafolio de ETFs de Alejo en eToro, revisa noticias y le envía alertas y sugerencias por correo.
El agente la lee al empezar cada ejecución y la edita al final si aprendió algo durable.
Alejo puede corregirlo editando este archivo, respondiendo el correo o diciéndoselo a Claude.

⚠️ ESTE REPO ES PÚBLICO: aquí NUNCA se escriben montos en dinero, saldos, unidades, número de cuenta ni datos personales. Solo tickers, porcentajes objetivo, precios de mercado y fechas.

## Portafolio (decidido por Alejo el 2026-12-15)
Estrategia núcleo–satélites, horizonte largo plazo, broker eToro, inversionista residente en Colombia.
| Rol | Ticker | Objetivo | Banda de rebalanceo | Precio de referencia (compra 2026-12-15) |
|---|---|---|---|---|
| Núcleo ("planeta") | CSPX.L — iShares Core S&P 500 UCITS (Irlanda, acumulativo, USD en LSE) | 70 % | 60–80 % | ~753,20 (orden ejecutada al abrir Londres el 16-dic; confirmar) |
| Satélite crecimiento | SMH — VanEck Semiconductor ETF | 15 % | 8–25 % | 417,75 |
| Satélite respaldo | VGIT — Vanguard Intermediate-Term Treasury | 15 % | 8–25 % | ~57,83 (orden pendiente al cierre del 15-dic; confirmar) |

- Sin apalancamiento (X1), sin Stop Loss ni Take Profit. Activos reales, no CFD.
- Aportes: Alejo transfiere un monto fijo en pesos el 15 de cada mes y lo reparte 70/15/15 a mano (la inversión recurrente de eToro exige mínimo USD 25 por ETF y monto fijo en USD, por eso no se usa).
- Por qué CSPX y no VOO/SPY: mismo índice; como residente en Colombia, CSPX tiene retención de dividendos del 15 % dentro del fondo (vs. 30 % en ETFs de EE. UU., Colombia no tiene tratado) y no expone al impuesto de sucesiones de EE. UU. (umbral USD 60.000). En eToro: comisión 0 en ETFs, sin timbre británico (ETFs exentos).
- Por qué VGIT y no oro como respaldo: en caídas por miedo a recesión o desplome de tecnología (2008, nov–dic 2026) los bonos del Tesoro subieron y el oro cayó. Debilidad de VGIT: crisis inflacionarias (2022). Si el portafolio crece, Alejo puede sumar oro (IAUM o GLDM) como un tercio del respaldo.

## Lista de vigilancia
- **En portafolio:** CSPX.L, SMH, VGIT.
- **Similares / alternativas:** VOO, IVV, SPYM (S&P 500 EE. UU.); QQQM (Nasdaq-100); SOXX (semis); AIQ, CHAT (IA amplia, tienen Anthropic); VGT (tecnología); IEI, SGOV, TLT (bonos); IAUM, GLDM (oro).
- **Emergentes de interés:** Anthropic (ANT, Nasdaq desde 2026-11-19; entra al Nasdaq-100 el 2026-12-21), y cualquier IPO grande de IA o chips (p. ej. OpenAI si sale a bolsa), nuevos ETFs de IA con costos razonables (< 0,60 %), cambios regulatorios a chips (controles de exportación), resultados de Nvidia/TSMC/Broadcom/hiperescaladores.

## Reglas de alerta (salvo corrección de Alejo)
Una alerta diaria se envía SOLO si se cumple al menos una:
1. **Movimiento fuerte:** CSPX.L o VGIT se mueven ≥ 3 % en un día o ≥ 6 % en la semana; SMH ≥ 5 % en un día o ≥ 10 % en la semana.
2. **Umbral de caída:** algún ETF del portafolio cruza por primera vez −10 %, −20 % o −30 % desde su máximo de 52 semanas (o vuelve a superar alguno hacia arriba).
3. **Rebalanceo:** el peso estimado de algún ETF sale de su banda (estimado con la variación de precio desde el precio de referencia o desde el último rebalanceo registrado en estado.json).
4. **Noticia material sobre un ETF del portafolio:** cambio de comisión, cambio de índice, fusión o cierre, cambio de domicilio o de política de distribución, suspensión de cotización en eToro.
5. **Evento macro o del sector con impacto directo:** decisión de la Fed fuera de lo esperado, controles de exportación de chips, resultados trimestrales que muevan semis > 5 %, crisis de crédito.
6. **Emergente / oportunidad:** noticia relevante de Anthropic (ANT) u otra IPO/ETF de IA de la lista, que merezca que Alejo decida algo.
Todo lo que no cumpla esto va solo al resumen semanal del viernes.

## Cómo sugerir movimientos (OBLIGATORIO)
- El agente NUNCA opera, nunca inicia sesión en eToro ni en ningún broker, nunca pide credenciales. Solo informa y sugiere; Alejo decide y ejecuta.
- Cada sugerencia lleva: qué (p. ej. "en el aporte del 15, poner 25 % en SMH en vez de 15 %"), por qué (datos con fuente y fecha), el argumento en contra, y el riesgo. Cierra con "Información, no asesoría financiera".
- Preferir sugerencias de **rebalanceo con los aportes nuevos** antes que vender (vender genera ganancia gravable en Colombia).
- Nunca sugerir apalancamiento, CFDs, ventas en corto, ETFs apalancados o inversos, ni concentrar > 10 % del portafolio en una sola acción individual (incluida ANT).
- No perseguir subidas: un activo que subió mucho no es razón para comprar más. Las caídas fuertes de un satélite solo justifican sobreponderarlo en el aporte si sigue dentro de su banda máxima.
- Si la evidencia es mixta, dilo así. Nadie sabe qué va a subir.

## Decisiones (de Alejo)
- 2026-12-15: Portafolio CSPX.L 70 / SMH 15 / VGIT 15 en eToro. Aportes mensuales el 15, repartidos a mano.
- 2026-12-15: Quiere alertas de los ETFs que tiene y de similares, revisión de noticias, sugerencias de movimientos según lo que pase, e información de emergentes (como Anthropic) para decidir compras y ventas.
- 2026-12-15: Los reportes llegan por correo a altose87@gmail.com.

## Correcciones (de Alejo)
(vacío)

## Fuentes
WebFetch solo abre URLs que hayan salido en un WebSearch de esa misma corrida: primero busca, luego abre el enlace del resultado.
- Precios y rendimientos: stockanalysis.com/etf/<ticker>/ (VGIT, SMH, VOO…), ishares.com (CSPX: "iShares Core S&P 500 UCITS ETF USD (Acc)"), justetf.com (CSPX / IE00B5BMR087), etf.com, totalrealreturns.com.
- Mercado y macro: LPL "Weekly Market Performance", Reuters, CNBC, Bloomberg (titulares), federalreserve.gov.
- Emisores: vaneck.com (SMH), investor.vanguard.com (VGIT), ishares.com (CSPX).
- TRM Colombia: dolar.wilkinsonpc.com.co o dolar-colombia.com (TRM vigente de la fecha).
- Disponibilidad en eToro: www.etoro.com/markets/<ticker> (cspx.l, smh, vgit…).

## Aprendizajes del agente
- 2026-12-16: CSPX.L abrió el 16-dic en 749,62 (Google Finance/Investing), no 753,20; Alejo no ha confirmado su precio real, se mantiene 753,20 como referencia. VGIT cerró el 15-dic en 57,83 (Fidelity), coincide con la referencia.
- 2026-12-16: WebFetch de finance.yahoo.com/quote/* devuelve copias viejas (no sirve para el cierre del día). Para cierres del día funcionan mejor los snippets de WebSearch: londonstockexchange.com y stockanalysis.com/quote/lon/CSPX (CSPX), Morningstar/Futu/Benzinga (SMH), Fidelity/Robinhood/advisors.vanguard.com (VGIT).
- 2026-12-16: La Fed decidió el 9-dic (subió 25 pb a 4,00–4,25 %, señala 2 alzas más en 2027); la próxima reunión es en enero 2027.
- 2026-12-17: Los precios de referencia reales (749,57 / 417,75 / 57,75) ya están confirmados en estado.json; la tabla de arriba queda como histórico. Para el día: el snippet de digital.fidelity.com (SMH) y cnbc.com/quotes/CSPX (CSPX en LSE) dan cotización fechada; para mercado, el resumen de AP "How major US stock indexes fared <fecha>". WebFetch a swingfolio.com y a cnbc.com live updates falla.
- 2026-12-17: CSPX.L cierra en Londres a las 11:30 a. m. ET; en días de rally o caída fuerte por la tarde en EE. UU., su variación del día queda corta y se "pone al día" al siguiente.
- 2026-12-18: El cierre LSE de CSPX del día es difícil de hallar; el NAV diario de ishares.com/uk/individual/en/products/253743 (snippet) sí sale y sirve de respaldo (NAV × variación del S&P 500 del día). WebFetch de stockanalysis.com/quote/lon/CSPX e investing.com historical devuelve copias viejas.
- 2026-12-18: Máximo 52 sem. de CSPX: 888,76 en LSE (6-ene-2026) parece un print anómalo; el máximo NAV de iShares es 843,55. Se sigue usando 888,76 para los umbrales hasta que Alejo diga otra cosa, pero se avisa la diferencia.
- 2026-12-18: Para el viernes: digital.fidelity.com (SMH/VGIT, cierre 4 PM fechado), fool.com "Stock Market Today" (VGIT, MU con cierre fechado), thecompanychronicle/investrade (índices y semana), Finviz snippet (SMH perf. semana/YTD).
- 2026-12-21: A las 6:40 p. m. los resúmenes de cierre del día aún no salen en WebSearch "standard"; con "extended" sí: swingfolio "US Close <fecha>" (S&P en el snippet), morningstar.com/etfs/xnas/smh/quote y robinhood.com/us/en/stocks/SMH (SMH fechado). VGIT del día no apareció.
- 2026-12-21: SMH paga dividendo anual con ex-date ~21-dic (2026: 1,2419 USD); ese día la caída de precio incluye el dividendo. SMH oscila alrededor del −30 % de su máximo (671,83): el umbral puede "parpadear" varios días seguidos.
- 2026-12-24: En Nochebuena Wall Street cierra a la 1 p. m. ET y la LSE a las 12:30 GMT; 25-dic y 1-ene sin mercado. El viernes 25-dic el resumen semanal usa los cierres del 24-dic (semana 21–24 dic).
- 2026-12-24: Para el cierre del día con WebSearch "extended": kalkine.com (NVDA/AVGO/AMD con precio de cierre y SOX), stocktitan.net "Stock Market Today <fecha>" y pro.thestreet.com/stock-market-today/<fecha> (SOX y chips), el ticker de fool.com da el cierre de ANT. SMH y VGIT exactos siguen sin aparecer en snippets.
- 2026-12-25: El snippet de investing.com/etfs/cs-etf-(ie)-on-s-p-500 da el cierre LSE de CSPX del día con fecha (24-dic: 799,74); el snippet de zacks.com/funds/etf/SMH/profile trae la lista de cierres de cada viernes (sirve para la variación semanal). VGIT: morningstar.com/etfs/xnas/vgit/quote da precio fechado pero a veces un día atrasado.
- 2026-12-28: La LSE cierra cuando un festivo británico cae en fin de semana y se traslada al lunes (28-dic-2026, Boxing Day sustituto): ese día CSPX.L no cotiza aunque Wall Street abra; revisar tradinghours.com/markets/lse. La LSE también tiene media jornada el 31-dic.
- 2026-12-28: Con WebSearch "extended" "SMH VanEck Semiconductor ETF <fecha>" el snippet de digital.fidelity.com dio el cierre 4:15 PM fechado; para VGIT el snippet de advisors.vanguard.com trae precios intradía cada 5 min del día.
- 2026-12-28: Una noticia que solo confirma un evento ya alertado (p. ej. la ley de chips que pasa a ser ley sin firma) y que no mueve SMH ≥ 5 % no se alerta de nuevo: va al resumen del viernes.
- 2026-12-29: El cierre oficial LSE de CSPX está en el snippet de londonstockexchange.com/stock/CSPX ("Closed at … on <fecha>"; 24-dic: 799,88, investing decía 799,74). A las 6:40 p. m. el del mismo día todavía no aparece: se estima con el S&P 500 hasta las 11:30 ET.
- 2026-12-29: SMH tuvo una segunda distribución pequeña (0,1696 USD, ex-date 29-dic) después de la anual del 21-dic; el live blog de stocktitan.net da la variación de cierre de SMH ajustada por dividendo.
- 2026-12-30: Búsqueda "CSPX.L iShares Core S&P 500 UCITS ETF USD Acc price <fecha>" (extended): el snippet de londonstockexchange.com/stock/CSPX/ishares/company-page da el cierre oficial del día anterior ("Previous close price • date") y trades intradía con hora; vanguardoffshore.com da el precio de mercado y NAV de VGIT del mismo día con fecha; el snippet de finance.yahoo.com/quote/SMH dice "fell/rose X % today".
- 2026-12-30: El cierre de ANT de Yahoo historical (152,84 el 29-dic) estaba mal; el real fue 150,34 (kalkine, jkn.co.kr). Contrastar el cierre de ANT con dos fuentes.
- 2026-12-30: Si un umbral queda a < 0,1 % sobre un precio ESTIMADO (p. ej. CSPX.L vs −10 %), no se avisa el cruce hasta confirmarlo con el cierre oficial del día siguiente.
- 2026-12-31: En la media jornada del 31-dic el snippet de londonstockexchange.com/stock/CSPX/ishares/company-page ya dio el precio del día (789,74) y el cierre oficial del 30-dic (795,37; el estimado 799,0 había quedado alto). Con "extended", a las 6:40 p. m. ya salen AP "How major US stock indexes fared <fecha>", fool.com y stocktitan con el cierre; SMH exacto en stockanalysis.com/etf/smh, VGIT casi al cierre en morningstar.com/etfs/xnas/vgit/quote.
- 2026-12-31: El precio de ANT de TipRanks (150,69 el 30-dic) era intradía; el cierre real fue 153,37 (coinglass, fool, financefeeds). Otra razón para contrastar ANT con dos fuentes.
