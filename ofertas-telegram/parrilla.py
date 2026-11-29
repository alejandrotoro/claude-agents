#!/usr/bin/env python3
"""Ofertas de parrilla y barril: afilador de cuchillos, guantes térmicos, delantal parrillero,
ganchos para barril y elementos para asar al barril.

scraper.py lo llama al terminar (cada hora, en GitHub Actions):
  1. Busca en las ofertas que scraper.py ya leyó de los canales de Telegram las que son de parrilla.
  2. Cada `cada_horas` horas revisa tiendas: proveedores de barriles (Shopify: Humo Barriles,
     Steak and Beer), Falabella, Homecenter, Éxito, Mercado Libre y Amazon.
  3. Guarda las ofertas vigentes en data/parrilla/actual.json (lo lee la pestaña del tablero)
     y el estado en data/parrilla/estado.json.
  4. Avisa por el mismo bot de Telegram, en un tema aparte "🔥 Parrilla y barril" si el chat lo
     permite; si no, en el chat de siempre con ese encabezado.

Solo lee páginas públicas: no inicia sesión, no agrega al carrito ni compra.
"""
from __future__ import annotations

import json
import os
import re
import sys
import time
from datetime import datetime, timedelta
from pathlib import Path
from urllib.parse import quote, quote_plus, urljoin

import requests
from bs4 import BeautifulSoup
from zoneinfo import ZoneInfo

BASE = Path(__file__).resolve().parent
DATA = BASE / "data"
DIR = DATA / "parrilla"
TZ = ZoneInfo("America/Bogota")
UA = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/131.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,application/json;q=0.8,*/*;q=0.7",
    "Accept-Language": "es-CO,es;q=0.9,en;q=0.8",
}

PRODUCTOS = {
    "afilador": "Afilador de cuchillos",
    "guantes": "Guantes térmicos",
    "delantal": "Delantal parrillero",
    "ganchos": "Ganchos para barril",
    "barril": "Barril y accesorios",
}
RE_PROD = [
    ("afilador", re.compile(r"\bafilad(?:or|ora|ores|oras)\b|\bchaira\b|piedra\s+(?:de\s+)?afilar|"
                            r"knife\s+sharpen|sharpening\s+(?:stone|rod|system)|honing\s+rod|whetstone", re.I)),
    ("guantes", re.compile(r"\bguantes?\b[^.\n]{0,60}\b(?:t[eé]rmic|calor|parrill|asad|bbq|barbacoa|horno|"
                           r"aramida|silicona|cocina|ahumad|barril)|"
                           r"(?:bbq|grill(?:ing)?|oven|smoker|heat[\s-]+resistant)\s+(?:cooking\s+)?gloves?", re.I)),
    ("delantal", re.compile(r"\bdelantal(?:es)?\b|\bapron\b", re.I)),
    ("ganchos", re.compile(r"\bganchos?\b[^.\n]{0,50}\b(?:barril|asad|carne|ahumad|parrill|bbq|giratori|"
                           r"pinchos?)|\bkit\s+(?:de\s+)?(?:\d+\s+)?ganchos|ganchos?\s+(?:x\s*\d+|grandes?|"
                           r"medianos?|pequeños?|universales)|\bmeat\s+hooks?\b|"
                           r"\bhooks?\b[^.\n]{0,30}\b(?:barrel|smoker|bbq)", re.I)),
    ("barril", re.compile(r"\bbarril(?:es)?\b|\bahumador(?:es|a)?\b|\bchoricera|\bcostillera|garra\s+de\s+oso|"
                          r"\bcarbonera\b|barrel\s+(?:grill|smoker)|drum\s+smoker", re.I)),
]
NO_PARRILLA = re.compile(r"cerveza|\bkeg\b|\bvino\b|whisk|roble|petr[oó]leo|aceite\s+de\s+motor|basura|"
                         r"agua\s+lluvia|ropa|cabello|pelo\b|peluquer|barber|manicur|bebe\b|beb[eé]s|"
                         r"perro|gato|mascota|jard[ií]n(?:er)?\s+guantes|nitrilo|l[aá]tex|moto(?:cicl)?|"
                         r"ciclismo|boxeo|gimnasio|gym|arquero|portero|soldad|mec[aá]nic|invierno|winter|t[aá]ctil|"
                         r"touch\s*screen|esqu[ií]|\bski\b|nieve|snow|stretch", re.I)
SET_CUCHILLOS = re.compile(r"(?:juego|set|bloque|kit)\s+(?:de\s+)?\d*\s*(?:piezas\s+(?:de\s+)?)?cuchillos|"
                           r"knife\s+(?:set|block)", re.I)
COMIDA = re.compile(r"\bsalsas?\b|condimento|pimienta|\bsal\b|borneo|pepper|sauce|marinad|recetario|"
                    r"gift\s*card|tarjeta\s+de\s+regalo|directv|bono\b", re.I)
TEMPORADA = [
    (re.compile(r"black\s*friday|viernes\s+negro", re.I), "Black Friday"),
    (re.compile(r"cyber", re.I), "Cyber"),
    (re.compile(r"navid|christmas|nochebuena", re.I), "Navidad"),
    (re.compile(r"hot\s*sale", re.I), "Hot Sale"),
    (re.compile(r"limited\s+time\s+deal|oferta\s+por\s+tiempo\s+limitado|oferta\s+rel[aá]mpago|lightning", re.I),
     "Tiempo limitado"),
    (re.compile(r"d[ií]a\s+sin\s+iva", re.I), "Día sin IVA"),
]


def log(*a):
    print(*a, flush=True)


def ahora() -> datetime:
    return datetime.now(TZ)


def clasificar(texto: str) -> str | None:
    if not texto or NO_PARRILLA.search(texto):
        return None
    for clave, rx in RE_PROD:
        if rx.search(texto):
            if clave == "afilador" and SET_CUCHILLOS.search(texto):
                return None  # juego de cuchillos que trae afilador: no es lo que se busca
            return clave
    return None


def temporada(texto: str) -> str | None:
    for rx, nombre in TEMPORADA:
        if rx.search(texto or ""):
            return nombre
    return None


def num_cop(v) -> float | None:
    """'1.179.900', '$ 599.900', 599900, '599900.00' -> 599900."""
    if v is None:
        return None
    if isinstance(v, (int, float)):
        return float(v)
    s = str(v).strip()
    m = re.search(r"\d[\d.,]*", s)
    if not m:
        return None
    s = m.group(0).rstrip(".,")
    if re.fullmatch(r"\d+\.\d{2}", s):            # 599900.00
        return float(s)
    if re.fullmatch(r"\d{1,3}(?:[.,]\d{3})+", s):  # 1.179.900 o 1,179,900
        return float(re.sub(r"[.,]", "", s))
    try:
        return float(s.replace(",", ""))
    except ValueError:
        return None


def num_usd(v) -> float | None:
    if v is None:
        return None
    m = re.search(r"\d[\d,]*(?:\.\d+)?", str(v))
    return float(m.group(0).replace(",", "")) if m else None


def pct(precio, antes) -> int | None:
    if not precio or not antes or antes <= precio:
        return None
    return int(round(100 * (antes - precio) / antes))


def leer_json(p: Path, defecto):
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except Exception:
        return defecto


def escribir_json(p: Path, obj):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(obj, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def oferta(**kw) -> dict:
    o = {"id": kw["id"], "fuente": kw["fuente"], "tipo_fuente": kw.get("tipo_fuente", "tienda"),
         "producto": kw["producto"], "titulo": re.sub(r"\s+", " ", kw.get("titulo") or "").strip()[:200],
         "url": kw.get("url"), "imagen": kw.get("imagen"), "moneda": kw.get("moneda", "COP"),
         "precio": kw.get("precio"), "precio_antes": kw.get("precio_antes"),
         "descuento": kw.get("descuento") or pct(kw.get("precio"), kw.get("precio_antes")),
         "cupon": kw.get("cupon"), "temporada": kw.get("temporada"), "nota": kw.get("nota")}
    for k in ("precio", "precio_antes"):
        if isinstance(o[k], float) and o[k] == int(o[k]):
            o[k] = int(o[k])
    return o


class Fuente:
    def __init__(self, nombre: str, sesion: requests.Session):
        self.nombre, self.s = nombre, sesion
        self.estado = {"ok": True, "leidos": 0, "ofertas": 0, "errores": []}

    def get(self, url, **kw):
        r = self.s.get(url, headers={**UA, **kw.pop("headers", {})}, timeout=kw.pop("timeout", 25), **kw)
        if r.status_code in (403, 429, 503):
            raise RuntimeError(f"HTTP {r.status_code} (posible bloqueo anti-bots)")
        r.raise_for_status()
        return r

    def error(self, donde, e):
        msg = f"{donde}: {str(e)[:160]}"
        self.estado["errores"].append(msg)
        log(f"  [{self.nombre}] {msg}")


# ---------------------------------------------------------------- Shopify (proveedores de barriles)
def shopify(tienda: dict, sesion, min_desc: int) -> tuple[list, dict]:
    f = Fuente(tienda["nombre"], sesion)
    base = tienda["url"].rstrip("/")
    out = []
    for page in range(1, 8):
        try:
            r = f.get(f"{base}/products.json", params={"limit": 250, "page": page},
                      headers={"Accept": "application/json"})
            prods = r.json().get("products", [])
        except Exception as e:
            f.error(f"página {page}", e)
            f.estado["ok"] = page > 1
            break
        if not prods:
            break
        for p in prods:
            f.estado["leidos"] += 1
            texto = " ".join([p.get("title", ""), p.get("product_type", ""), " ".join(p.get("tags", []))])
            if COMIDA.search(texto):
                continue
            prod = clasificar(p.get("title", "")) or "barril"   # proveedor de barriles: lo demás es del barril
            img = (p.get("images") or [{}])[0].get("src")
            mejor = None
            for v in p.get("variants", []):
                if not v.get("available", True):
                    continue
                precio, antes = num_cop(v.get("price")), num_cop(v.get("compare_at_price"))
                d = pct(precio, antes)
                if d and d >= min_desc and (mejor is None or precio < mejor[0]):
                    mejor = (precio, antes, d, v)
            if not mejor:
                continue
            precio, antes, d, v = mejor
            titulo = p["title"] + ("" if v.get("title") in (None, "Default Title") else f" — {v['title']}")
            out.append(oferta(id=f"{tienda['id']}:{p['id']}", fuente=tienda["nombre"], tipo_fuente="proveedor",
                              producto=prod, titulo=titulo, url=f"{base}/products/{p['handle']}", imagen=img,
                              precio=precio, precio_antes=antes, descuento=d,
                              temporada=temporada(texto) or tienda.get("temporada")))
        if len(prods) < 250:
            break
        time.sleep(1)
    f.estado["ofertas"] = len(out)
    return out, f.estado


# ---------------------------------------------------------------- Falabella / Homecenter (__NEXT_DATA__)
def next_data(html: str):
    m = re.search(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>', html, re.S)
    return json.loads(m.group(1)) if m else None


def caminar(obj, pred, out=None, prof=0):
    out = [] if out is None else out
    if prof > 40:
        return out
    if isinstance(obj, dict):
        if pred(obj):
            out.append(obj)
            return out
        for v in obj.values():
            caminar(v, pred, out, prof + 1)
    elif isinstance(obj, list):
        for v in obj:
            caminar(v, pred, out, prof + 1)
    return out


def textos(obj, claves=("label", "text", "title", "name", "value")) -> str:
    vals = []

    def w(o, d=0):
        if d > 6:
            return
        if isinstance(o, dict):
            for k, v in o.items():
                if isinstance(v, str) and any(c in k.lower() for c in claves):
                    vals.append(v)
                else:
                    w(v, d + 1)
        elif isinstance(o, list):
            for v in o:
                w(v, d + 1)
    w(obj)
    return " ".join(vals)


def falabella_like(tienda: dict, consultas: list[str], sesion, min_desc: int) -> tuple[list, dict]:
    f = Fuente(tienda["nombre"], sesion)
    out, vistos = [], set()
    for q in consultas:
        url = tienda["busqueda"].format(q=quote_plus(q))
        try:
            html = f.get(url).text
            nd = next_data(html)
            if not nd:
                raise RuntimeError("la página no trae __NEXT_DATA__ (¿cambió o bloqueo?)")
        except Exception as e:
            f.error(q, e)
            continue
        items = caminar(nd, lambda d: isinstance(d.get("prices"), list) and
                        (d.get("displayName") or d.get("productName") or d.get("name")))
        f.estado["leidos"] += len(items)
        for it in items:
            titulo = it.get("displayName") or it.get("productName") or it.get("name")
            marca = it.get("brand") or ""
            prod = clasificar(f"{titulo} {marca}")
            if not prod:
                continue
            normales, tachados, cmr = [], [], []
            for p in it.get("prices", []):
                if not isinstance(p, dict):
                    continue
                vals = p.get("price") if isinstance(p.get("price"), list) else [p.get("price")]
                v = num_cop((vals or [None])[0])
                if not v:
                    continue
                tipo = str(p.get("type", "")).lower()
                if p.get("crossed"):
                    tachados.append(v)
                elif "cmr" in tipo:
                    cmr.append(v)
                else:
                    normales.append(v)
            if not normales and cmr:
                normales = cmr[:]
            if not normales:
                continue
            precio = min(normales)
            antes = max(tachados + [n for n in normales if n > precio], default=None)
            d = pct(precio, antes)
            extra = textos({k: v for k, v in it.items() if "badge" in k.lower() or "sticker" in k.lower()
                            or "promo" in k.lower() or "event" in k.lower()})
            cup = None
            mc = re.search(r"cup[oó]n[:\s]+([A-Z0-9]{4,16})", extra, re.I)
            if mc:
                cup = mc.group(1).upper()
            nota = None
            if cmr and min(cmr) < precio:
                nota = f"Con tarjeta CMR: ${int(min(cmr)):,}".replace(",", ".")
            if not ((d and d >= min_desc) or cup):
                continue
            pid = str(it.get("skuId") or it.get("productId") or it.get("id") or titulo)
            if pid in vistos:
                continue
            vistos.add(pid)
            link = it.get("url") or ""
            if link and not link.startswith("http"):
                link = urljoin(tienda["url"], link)
            imgs = it.get("mediaUrls") or []
            img = imgs[0] if imgs and isinstance(imgs[0], str) else None
            if img and img.startswith("//"):
                img = "https:" + img
            out.append(oferta(id=f"{tienda['id']}:{pid}", fuente=tienda["nombre"], producto=prod,
                              titulo=f"{titulo} · {marca}" if marca and marca.lower() not in titulo.lower() else titulo,
                              url=link, imagen=img, precio=precio, precio_antes=antes, descuento=d, cupon=cup,
                              temporada=temporada(extra), nota=nota))
        time.sleep(2)
    f.estado["ok"] = len(f.estado["errores"]) < len(consultas)
    f.estado["ofertas"] = len(out)
    return out, f.estado


# ---------------------------------------------------------------- Éxito (VTEX)
def vtex(tienda: dict, consultas: list[str], sesion, min_desc: int) -> tuple[list, dict]:
    f = Fuente(tienda["nombre"], sesion)
    out, vistos = [], set()
    base = tienda["url"].rstrip("/")
    for q in consultas:
        try:
            r = f.get(f"{base}/api/catalog_system/pub/products/search", params={"ft": q, "_from": 0, "_to": 39},
                      headers={"Accept": "application/json"})
            prods = r.json()
            if not isinstance(prods, list):
                raise RuntimeError("respuesta inesperada")
        except Exception as e:
            f.error(q, e)
            continue
        f.estado["leidos"] += len(prods)
        for p in prods:
            titulo = p.get("productName") or ""
            prod = clasificar(f"{titulo} {p.get('brand', '')}")
            if not prod:
                continue
            try:
                item = p["items"][0]
                co = item["sellers"][0]["commertialOffer"]
            except (KeyError, IndexError, TypeError):
                continue
            if not co.get("AvailableQuantity", 1):
                continue
            precio = num_cop(co.get("Price"))
            antes = max(filter(None, [num_cop(co.get("ListPrice")), num_cop(co.get("PriceWithoutDiscount"))]),
                        default=None)
            d = pct(precio, antes)
            promos = " ".join(t.get("Name", "") for t in (co.get("Teasers") or []) + (co.get("PromotionTeasers") or [])
                              if isinstance(t, dict))
            if not (d and d >= min_desc):
                continue
            pid = str(p.get("productId"))
            if pid in vistos:
                continue
            vistos.add(pid)
            img = ((item.get("images") or [{}])[0]).get("imageUrl")
            link = p.get("link") or f"{base}/{p.get('linkText', '')}/p"
            out.append(oferta(id=f"{tienda['id']}:{pid}", fuente=tienda["nombre"], producto=prod, titulo=titulo,
                              url=link, imagen=img, precio=precio, precio_antes=antes, descuento=d,
                              temporada=temporada(promos)))
        time.sleep(2)
    f.estado["ok"] = len(f.estado["errores"]) < len(consultas)
    f.estado["ofertas"] = len(out)
    return out, f.estado


# ---------------------------------------------------------------- Mercado Libre (listado HTML)
def mercadolibre(tienda: dict, consultas: list[str], sesion, min_desc: int) -> tuple[list, dict]:
    f = Fuente(tienda["nombre"], sesion)
    out, vistos = [], set()
    for q in consultas:
        url = "https://listado.mercadolibre.com.co/" + quote(re.sub(r"\s+", "-", q.strip().lower()))
        try:
            r = f.get(url)
            if "account-verification" in r.url or "/gz/" in r.url:
                raise RuntimeError("Mercado Libre pidió verificación (bloqueo anti-bots)")
            soup = BeautifulSoup(r.text, "html.parser")
        except Exception as e:
            f.error(q, e)
            continue
        cards = soup.select("div.poly-card, li.ui-search-layout__item")
        f.estado["leidos"] += len(cards)
        for c in cards[:48]:
            a = c.select_one("a.poly-component__title, h3 a, a.ui-search-link")
            if not a:
                continue
            titulo = a.get_text(" ", strip=True)
            prod = clasificar(titulo)
            if not prod:
                continue
            cur = c.select_one(".poly-price__current .andes-money-amount__fraction") or \
                c.select_one(".andes-money-amount:not(.andes-money-amount--previous) .andes-money-amount__fraction")
            prev = c.select_one(".andes-money-amount--previous .andes-money-amount__fraction")
            precio, antes = num_cop(cur.get_text() if cur else None), num_cop(prev.get_text() if prev else None)
            d = pct(precio, antes)
            txt = c.get_text(" ", strip=True)
            cup = None
            mc = re.search(r"cup[oó]n[^\d$]{0,20}(\d{1,2}\s*%\s*OFF|\$\s*[\d.]+\s*OFF)", txt, re.I)
            if mc:
                cup = "Cupón " + mc.group(1)
            if not ((d and d >= min_desc) or cup):
                continue
            link = a.get("href", "").split("#")[0]
            pid = (re.search(r"MCO-?\d+", link) or re.search(r".{0,60}", link)).group(0).replace("-", "")
            if pid in vistos:
                continue
            vistos.add(pid)
            im = c.select_one("img")
            img = (im.get("data-src") or im.get("src")) if im else None
            if img and img.startswith("data:"):
                img = None
            out.append(oferta(id=f"{tienda['id']}:{pid}", fuente=tienda["nombre"], producto=prod, titulo=titulo,
                              url=link, imagen=img, precio=precio, precio_antes=antes, descuento=d, cupon=cup,
                              temporada=temporada(txt)))
        time.sleep(2)
    f.estado["ok"] = len(f.estado["errores"]) < len(consultas)
    f.estado["ofertas"] = len(out)
    return out, f.estado


# ---------------------------------------------------------------- Amazon (búsqueda)
def amazon(tienda: dict, consultas: list[str], sesion, min_desc: int) -> tuple[list, dict]:
    f = Fuente(tienda["nombre"], sesion)
    out, vistos = [], set()
    for q in consultas:
        try:
            r = f.get("https://www.amazon.com/s", params={"k": q},
                      headers={"Accept-Language": "en-US,en;q=0.9"})
            if "captcha" in r.text[:20000].lower() or "api-services-support@amazon.com" in r.text:
                raise RuntimeError("Amazon pidió CAPTCHA (bloqueo anti-bots)")
            soup = BeautifulSoup(r.text, "html.parser")
        except Exception as e:
            f.error(q, e)
            if "CAPTCHA" in str(e):
                break
            continue
        res = soup.select('div[data-component-type="s-search-result"]')
        f.estado["leidos"] += len(res)
        for c in res[:30]:
            asin = c.get("data-asin")
            if not asin or asin in vistos:
                continue
            h = c.select_one("h2")
            titulo = h.get_text(" ", strip=True) if h else ""
            txt = c.get_text(" ", strip=True)
            if re.search(r"\bSponsored\b", txt[:200]):
                continue
            prod = clasificar(titulo)
            if not prod:
                continue
            cur = c.select_one("span.a-price:not(.a-text-price) span.a-offscreen")
            prev = c.select_one("span.a-price.a-text-price span.a-offscreen")
            precio, antes = num_usd(cur.get_text() if cur else None), num_usd(prev.get_text() if prev else None)
            d = pct(precio, antes)
            cup = None
            mc = re.search(r"Save\s+(\d{1,2}%|\$[\d.]+)\s+with coupon", txt, re.I)
            if mc:
                cup = f"Cupón {mc.group(1)}"
            if not ((d and d >= min_desc) or cup):
                continue
            vistos.add(asin)
            im = c.select_one("img.s-image")
            out.append(oferta(id=f"amazon:{asin}", fuente="Amazon", producto=prod, titulo=titulo,
                              url=f"https://www.amazon.com/dp/{asin}", imagen=im.get("src") if im else None,
                              moneda="USD", precio=precio, precio_antes=antes, descuento=d, cupon=cup,
                              temporada=temporada(txt), nota="Confirma en la página que envía a Colombia"))
        time.sleep(3)
    f.estado["ok"] = len(f.estado["errores"]) < len(consultas)
    f.estado["ofertas"] = len(out)
    return out, f.estado


LECTORES = {"shopify": None, "falabella": falabella_like, "vtex": vtex, "mercadolibre": mercadolibre,
            "amazon": amazon}


# ---------------------------------------------------------------- Telegram (lo que scraper.py ya leyó)
def desde_telegram(dias: int) -> list[dict]:
    out = []
    hoy = ahora().date()
    for i in range(dias):
        d = (hoy - timedelta(days=i)).isoformat()
        j = leer_json(DATA / "dias" / f"{d}.json", {})
        for o in j.get("ofertas", []):
            texto = " ".join([o.get("titulo", ""), o.get("categoria", ""), " ".join(o.get("etiquetas", [])),
                              o.get("texto", "")])
            prod = clasificar(" ".join([o.get("titulo", ""), " ".join(o.get("etiquetas", []))])) or \
                clasificar(texto[:400])
            if not prod:
                continue
            tipo = o.get("tipo_cupon")
            cup = o.get("codigo") or ("Cupón para marcar (clip)" if tipo == "clip" else "Con cupón" if tipo else None)
            out.append(oferta(id=f"tg:{o['id']}", fuente=f"Telegram · {o['canal']}", tipo_fuente="telegram",
                              producto=prod, titulo=o.get("titulo"),
                              url=o.get("link_amazon") or o.get("link_oferta") or o.get("link_post"),
                              imagen=o.get("imagen"), moneda=o.get("moneda") or "USD", precio=o.get("precio"),
                              descuento=o.get("descuento"), cupon=cup, temporada=temporada(texto),
                              nota=f"Publicada {o.get('fecha')} {o.get('hora')} · {o.get('tienda')}") |
                       {"link_post": o.get("link_post"), "ts": o.get("ts")})
    return out


# ---------------------------------------------------------------- alertas por el bot
def tg(token, metodo, **data):
    try:
        r = requests.post(f"https://api.telegram.org/bot{token}/{metodo}", data=data, timeout=20)
        return r.json()
    except Exception as e:
        return {"ok": False, "description": str(e)[:200]}


def esc(s) -> str:
    return str(s or "").replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def dinero(v, moneda) -> str:
    if v is None:
        return ""
    if moneda == "COP":
        return "$" + f"{int(v):,}".replace(",", ".")
    return f"US${v:g}"


def texto_alerta(o: dict, con_encabezado: bool) -> str:
    l = []
    if con_encabezado:
        l.append("🔥 <b>PARRILLA Y BARRIL</b>")
    l.append(f"<b>{esc(PRODUCTOS.get(o['producto'], o['producto']))}</b> · {esc(o['fuente'])}"
             + (f" · {esc(o['temporada'])}" if o.get("temporada") else ""))
    l.append(esc(o["titulo"]))
    p = []
    if o.get("precio") is not None:
        p.append(("<s>" + dinero(o["precio_antes"], o["moneda"]) + "</s> → " if o.get("precio_antes") else "")
                 + "<b>" + dinero(o["precio"], o["moneda"]) + "</b>")
    if o.get("descuento"):
        p.append(f"-{o['descuento']}%")
    if o.get("cupon"):
        c = o["cupon"]
        p.append(f"Código: <code>{esc(c)}</code>" if re.fullmatch(r"[A-Z0-9]{4,16}", c) else esc(c))
    if p:
        l.append(" · ".join(p))
    if o.get("nota"):
        l.append(f"<i>{esc(o['nota'])}</i>")
    if o.get("url"):
        l.append(f'<a href="{esc(o["url"])}">Abrir oferta</a>')
    return "\n".join(l)


def preparar_tema(token, chat, est) -> int | None:
    """Intenta un tema aparte en el chat privado con el bot (requiere temas activados para el bot)."""
    tema = est.setdefault("tema", {})
    if tema.get("id"):
        return tema["id"]
    hoy = ahora().date().isoformat()
    if tema.get("intentado") == hoy:
        return None
    tema["intentado"] = hoy
    res = tg(token, "createForumTopic", chat_id=chat, name="🔥 Parrilla y barril", icon_color=16478047)
    if res.get("ok"):
        tema["id"] = res["result"]["message_thread_id"]
        tema.pop("error", None)
        tg(token, "sendMessage", chat_id=chat, message_thread_id=tema["id"], parse_mode="HTML",
           text="🔥 <b>Parrilla y barril</b>\nAquí te llegan aparte las ofertas de afiladores, guantes térmicos, "
                "delantales, ganchos y todo lo del barril.")
        return tema["id"]
    tema["error"] = res.get("description")
    log("  parrilla: sin tema aparte:", res.get("description"))
    return None


def enviar(token, chat, thread, texto, foto=None):
    extra = {"message_thread_id": thread} if thread else {}
    res = {"ok": False}
    if foto:
        res = tg(token, "sendPhoto", chat_id=chat, photo=foto, caption=texto[:1020], parse_mode="HTML", **extra)
    if not res.get("ok"):
        res = tg(token, "sendMessage", chat_id=chat, text=texto, parse_mode="HTML",
                 disable_web_page_preview="true", **extra)
    if not res.get("ok") and res.get("error_code") == 429:
        time.sleep(int(res.get("parameters", {}).get("retry_after", 5)) + 1)
        res = tg(token, "sendMessage", chat_id=chat, text=texto, parse_mode="HTML",
                 disable_web_page_preview="true", **extra)
    return res.get("ok", False)


# ---------------------------------------------------------------- principal
def main():
    cfg = leer_json(BASE / "config.json", {}).get("parrilla", {})
    if not cfg.get("activo", True):
        log("parrilla: desactivado en config.json")
        return
    est = leer_json(DIR / "estado.json", {})
    prev = leer_json(DIR / "actual.json", {}).get("ofertas", [])
    ts = ahora()
    ts_s = ts.isoformat(timespec="seconds")
    sesion = requests.Session()

    # 1) Telegram
    tele = desde_telegram(int(cfg.get("dias_telegram", 7)))
    log(f"parrilla: {len(tele)} ofertas de parrilla en los canales")

    # 2) Tiendas, cada `cada_horas`
    fuentes = est.setdefault("fuentes", {})
    ult = est.get("ultima_revision_tiendas")
    toca = not ult or ts - datetime.fromisoformat(ult) >= timedelta(hours=float(cfg.get("cada_horas", 2))) - timedelta(minutes=10)
    if os.environ.get("PARRILLA_FORZAR"):
        toca = True
    nuevas_tienda, refrescadas = [], set()
    if toca:
        cons = cfg.get("consultas", {})
        t0 = time.monotonic()
        for t in cfg.get("tiendas", []):
            if not t.get("activa", True):
                continue
            if time.monotonic() - t0 > float(cfg.get("max_minutos_tiendas", 6)) * 60:
                log(f"  {t['nombre']}: se pasa a la siguiente corrida (límite de tiempo)")
                continue
            try:
                if t["tipo"] == "shopify":
                    ofs, e = shopify(t, sesion, int(t.get("min_descuento", cfg.get("min_descuento_proveedor", 5))))
                else:
                    q = cons.get(t.get("consultas", "es"), [])
                    ofs, e = LECTORES[t["tipo"]](t, q, sesion, int(t.get("min_descuento", cfg.get("min_descuento", 10))))
            except Exception as ex:
                ofs, e = [], {"ok": False, "leidos": 0, "ofertas": 0, "errores": [str(ex)[:200]]}
            e["fecha"] = ts_s
            fuentes[t["nombre"]] = e
            log(f"  {t['nombre']}: {e['leidos']} leídos, {len(ofs)} ofertas, {len(e['errores'])} errores")
            if e.get("ok") or ofs:
                refrescadas.add(t["nombre"])
            nuevas_tienda.extend(ofs)
        est["ultima_revision_tiendas"] = ts_s

    # 3) Ofertas vigentes: lo refrescado reemplaza; lo de fuentes que fallaron se conserva
    vistos_antes = {o["id"]: o for o in prev}
    actuales = [o for o in prev if o.get("tipo_fuente") != "telegram" and o["fuente"] not in refrescadas]
    for o in actuales:
        o["sin_confirmar"] = True
    for o in nuevas_tienda + tele:
        o["visto"] = vistos_antes.get(o["id"], {}).get("visto", ts_s)
        o["actualizado"] = ts_s
        actuales.append(o)
    uniq = {}
    for o in actuales:
        uniq[o["id"]] = o
    actuales = sorted(uniq.values(), key=lambda o: (-(o.get("descuento") or 0), o["titulo"]))

    # 4) Alertas (nuevas o con precio más bajo)
    avisadas = est.setdefault("avisadas", {})
    primera = not est.get("inicializado")
    por_avisar = []
    for o in actuales:
        if o.get("sin_confirmar"):
            continue
        a = avisadas.get(o["id"])
        p = o.get("precio")
        if a is None:
            por_avisar.append(o)
        elif p is not None and a.get("precio") is not None and p < a["precio"] * 0.97:
            por_avisar.append(o | {"nota": (o.get("nota") or "") + " · bajó otra vez"})
        elif a.get("cupon") != o.get("cupon") and o.get("cupon"):
            por_avisar.append(o)
    por_avisar.sort(key=lambda o: (o.get("tipo_fuente") != "telegram", -(o.get("descuento") or 0)))

    token = os.environ.get("TELEGRAM_BOT_TOKEN", "").strip()
    chat = leer_json(DATA / "estado.json", {}).get("telegram_chat_id")
    enviadas = 0
    alertas_ok = bool(token and chat and cfg.get("alertas", True))
    if alertas_ok and por_avisar:
        thread = preparar_tema(token, chat, est)
        if primera:
            cnt = {}
            for o in por_avisar:
                cnt[o["producto"]] = cnt.get(o["producto"], 0) + 1
            lineas = [f"• {PRODUCTOS[k]}: {v}" for k, v in cnt.items()]
            top = sorted(por_avisar, key=lambda o: -(o.get("descuento") or 0))[:5]
            txt = ("🔥 <b>PARRILLA Y BARRIL</b> — empecé a vigilar estas ofertas\n" + "\n".join(lineas) +
                   "\n\n<b>Las 5 con más descuento:</b>\n" +
                   "\n".join(f"• -{o.get('descuento') or '?'}% {esc(o['titulo'][:70])} · {esc(o['fuente'])} "
                             f"<a href=\"{esc(o['url'])}\">ver</a>" for o in top) +
                   "\n\nDesde ahora solo te aviso lo nuevo o lo que baje más. Todo está en la pestaña "
                   "«Parrilla y barril» del tablero.")
            if enviar(token, chat, thread, txt):
                enviadas = 1
        else:
            maxn = int(cfg.get("max_alertas", 15))
            for o in por_avisar[:maxn]:
                if enviar(token, chat, thread, texto_alerta(o, con_encabezado=not thread),
                          o.get("imagen") if cfg.get("con_foto", True) else None):
                    enviadas += 1
                time.sleep(1.1)
            if len(por_avisar) > maxn:
                enviar(token, chat, thread, f"🔥 …y {len(por_avisar) - maxn} ofertas más de parrilla. "
                                            "Míralas en la pestaña «Parrilla y barril» del tablero.")
    if alertas_ok or not por_avisar:
        for o in por_avisar:
            avisadas[o["id"]] = {"precio": o.get("precio"), "cupon": o.get("cupon"), "fecha": ts_s}
        est["inicializado"] = True
    # olvidar avisos de hace más de 45 días que ya no están vigentes (si reaparecen, se avisa otra vez)
    vig = {o["id"] for o in actuales}
    lim = (ts - timedelta(days=45)).isoformat()
    for k in [k for k, a in avisadas.items() if k not in vig and a.get("fecha", "") < lim]:
        avisadas.pop(k)

    est["ultima_ejecucion"] = {"fecha": ts_s, "ofertas": len(actuales), "nuevas": len(por_avisar),
                               "alertas": enviadas, "tiendas_revisadas": toca}
    escribir_json(DIR / "actual.json", {"actualizado": ts_s, "productos": PRODUCTOS, "ofertas": actuales,
                                       "fuentes": {k: {kk: v.get(kk) for kk in ("ok", "leidos", "ofertas", "fecha",
                                                                              "errores")}
                                                   for k, v in fuentes.items()},
                                       "tema_telegram": bool(est.get("tema", {}).get("id"))})
    escribir_json(DIR / "estado.json", est)
    log(f"parrilla: {len(actuales)} vigentes, {len(por_avisar)} nuevas, {enviadas} alertas")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:  # nunca tumbar el flujo principal de ofertas
        log("parrilla: error", repr(e))
        sys.exit(0)
