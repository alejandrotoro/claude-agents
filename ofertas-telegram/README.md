# ofertas-telegram

Tu propio "grupo de ofertas": cada hora GitHub Actions lee la vista pública de los canales de Telegram de `config.json`
(hoy `t.me/s/DescuentosHome` y `t.me/s/DescuentosTech`), guarda cada oferta por día y te avisa por un bot de Telegram
las que traen código o cupón. El tablero (página de Claude) lee estos archivos.

## Archivos
- `scraper.py` — lector y alertas (solo lee la vista pública; no inicia sesión ni escribe en los canales).
- `config.json` — canales y reglas de alerta (`min_descuento`, `categorias_excluidas`, `solo_categorias`, `tiendas`, `palabras_excluidas`, `max_por_corrida`).
- `data/dias/AAAA-MM-DD.json` — ofertas del día (hora de Bogotá), una por línea.
- `data/manifest.json` — días disponibles y resumen; `data/estado.json` — último mensaje leído por canal y chat del bot.
- Workflow: `.github/workflows/ofertas-telegram.yml` (cada hora, minuto 7 UTC; también se puede correr a mano en *Actions → ofertas-telegram → Run workflow*).

## Activar el bot (una sola vez)
1. En Telegram abre **@BotFather** → `/newbot` → ponle nombre → copia el token.
2. En GitHub: repo `claude-agents` → *Settings → Secrets and variables → Actions → New repository secret* → nombre `TELEGRAM_BOT_TOKEN`, valor el token.
3. Abre tu bot en Telegram y escríbele `/start`. En la siguiente corrida queda enlazado y te manda "✅ Listo".

Costo: GitHub Actions gratis (repos privados tienen 2.000 min/mes; esto usa ~750).

## Parrilla y barril (aparte)
`parrilla.py` lo llama `scraper.py` al terminar y vigila afiladores de cuchillos, guantes térmicos,
delantales parrilleros, ganchos para barril y elementos para asar al barril:
- **Telegram**: toma de lo que ya leyó `scraper.py` las ofertas de parrilla (y las saca de las alertas normales).
- **Tiendas** (cada `cada_horas`): proveedores de barriles en Shopify (Humo Barriles, Steak and Beer — se pueden
  agregar más en `config.json → parrilla.tiendas`), Falabella, Homecenter, Éxito, Mercado Libre y Amazon.
  Cuenta como oferta cualquier cupón o descuento (≥5 % en proveedores, ≥10 % en tiendas, ≥20 % o cupón en Amazon)
  y marca la temporada (Black Friday, Cyber, Navidad…) cuando la tienda la indica.
- **Alertas**: por el mismo bot, en un tema "🔥 Parrilla y barril" si el chat admite temas; si no, en el chat de
  siempre con ese encabezado. Solo lo nuevo o lo que baje más de 3 %.
- **Datos**: `data/parrilla/actual.json` (ofertas vigentes, lo lee la pestaña del tablero) y `data/parrilla/estado.json`
  (avisos enviados y estado de cada tienda). Las tiendas que bloqueen la lectura aparecen con su error en el tablero.
