#!/usr/bin/env python3
"""Troca o texto visível "Gramophone" por "Player" nos strings.xml.

Reaplicável: rode de novo depois de cada merge com o upstream (ele traz textos novos).
Regras:
- só mexe no CONTEÚDO de <string ...>...</string> (comentários e nomes de chave ficam como estão);
- app_name vira "Player" em todos os idiomas (inclusive os de outro alfabeto);
- não mexe em texto com URL/github/pacote (créditos e licenças ficam como estão).
Uso: python3 scripts/aplicar_nome_player.py
"""
import glob, re, sys

NOVO = "Player"
PULAR = ("http", "github.com", "org.akanework", "licen")  # trechos que indicam crédito/URL
padrao = re.compile(r'(<string\b([^>]*)>)(.*?)(</string>)', re.S)

total = 0
for arq in sorted(glob.glob("app/src/main/res/values*/strings.xml")):
    txt = open(arq, encoding="utf-8").read()

    def troca(m):
        global total
        abre, attrs, corpo, fecha = m.groups()
        if 'name="app_name"' in attrs:
            novo = NOVO
        elif "Gramophone" in corpo and not any(p in corpo.lower() for p in PULAR):
            novo = corpo.replace("Gramophone", NOVO)
        else:
            return m.group(0)
        if novo != corpo:
            total += 1
        return abre + novo + fecha

    novo_txt = padrao.sub(troca, txt)
    if novo_txt != txt:
        open(arq, "w", encoding="utf-8", newline="").write(novo_txt)
print(f"{total} textos ajustados")
