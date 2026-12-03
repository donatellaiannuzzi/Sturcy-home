"""Crea preview.html: la stessa pagina di index.html senza <!DOCTYPE>/<html>/<head>/<body>,
nel formato richiesto per la pubblicazione come link condivisibile."""
import re, pathlib
src = pathlib.Path(__file__).with_name("index.html").read_text(encoding="utf-8")
head = re.search(r"<head>(.*?)</head>", src, re.S).group(1)
body = re.search(r"<body>(.*?)</body>", src, re.S).group(1)
head = re.sub(r'<meta (charset|name="viewport")[^>]*>\s*', "", head)
title = re.search(r"<title>.*?</title>", head).group(0)
head = head.replace(title, "", 1)
# Nel link di claude.ai le mappe esterne (OpenStreetMap) sono bloccate: lì si usa la mappa statica della casa.
flag = "<script>window.STURCY_MAP_STATIC = true;</script>"
pathlib.Path(__file__).with_name("preview.html").write_text(title + "\n" + head.strip() + "\n" + flag + "\n" + body.strip() + "\n", encoding="utf-8")
