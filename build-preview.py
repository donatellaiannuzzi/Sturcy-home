"""Crea preview.html: la stessa pagina di index.html senza <!DOCTYPE>/<html>/<head>/<body>,
nel formato richiesto per la pubblicazione come link condivisibile."""
import re, pathlib
src = pathlib.Path(__file__).with_name("index.html").read_text(encoding="utf-8")
head = re.search(r"<head>(.*?)</head>", src, re.S).group(1)
body = re.search(r"<body>(.*?)</body>", src, re.S).group(1)
# config.js contiene la chiave Google Maps: non deve MAI finire nell'anteprima pubblica.
body = re.sub(r'\s*<!--[^>]*Configurazione locale[^>]*-->', "", body)
body = re.sub(r'\s*<script src="config\.js"></script>', "", body)
head = re.sub(r'<meta (charset|name="viewport")[^>]*>\s*', "", head)
# config.js contiene la chiave Google Maps: non deve MAI finire nell'anteprima pubblica.
head = re.sub(r'\s*<!--[^>]*Chiave Google Maps[^>]*-->', "", head)
head = re.sub(r'\s*<script src="config\.js"></script>', "", head)
body = re.sub(r'\s*<!--[^>]*Chiave Google Maps[^>]*-->', "", body)
body = re.sub(r'\s*<script src="config\.js"></script>', "", body)
title = re.search(r"<title>.*?</title>", head).group(0)
head = head.replace(title, "", 1)
# Nel link di claude.ai Google Maps non può funzionare (script esterni bloccati): lì si usa la mappa statica.
flag = "<script>window.STURCY_MAP_STATIC = true;</script>"
pathlib.Path(__file__).with_name("preview.html").write_text(title + "\n" + head.strip() + "\n" + flag + "\n" + body.strip() + "\n", encoding="utf-8")
out = pathlib.Path(__file__).with_name("preview.html").read_text(encoding="utf-8")
assert not re.search(r"<script[^>]*config\.js", out) and "STURCY_CONFIG = {" not in out, "config.js non deve comparire in preview.html"
