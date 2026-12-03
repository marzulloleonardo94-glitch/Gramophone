#!/usr/bin/env python3
"""Gera os PNGs do ícone para Android 7 ou anterior (sem adaptive icon) e o ícone de 512px.
Python puro (sem Pillow). Desenha o mesmo ícone do SVG de 108x108: pasta + disco.
Uso: python3 scripts/gerar_icones_legado.py
"""
import os, struct, zlib

BG, OURO = (0x14, 0x14, 0x17), (0xE8, 0xA5, 0x4B)

def dentro_pasta(x, y):
    if not (26 <= x <= 82 and 36 <= y <= 78): return False
    if x <= 46: ok = True                      # bloco da esquerda (inclui a aba)
    elif x < 52: ok = y >= 36 + (x - 46)       # diagonal da aba
    else: ok = y >= 42
    if not ok: return False
    for cx, cy, sx, sy in ((30, 40, -1, -1), (78, 46, 1, -1), (78, 74, 1, 1), (30, 74, -1, 1)):
        if (x - cx) * sx > 0 and (y - cy) * sy > 0 and (x - cx) ** 2 + (y - cy) ** 2 > 16:
            return False
    return True

def cor_no_ponto(x, y):
    """cor do ícone no ponto (x,y) do espaço 108x108"""
    d = (x - 54) ** 2 + (y - 61) ** 2
    if d <= 12.25: return OURO
    if d <= 144: return BG
    return OURO if dentro_pasta(x, y) else BG

def png(caminho, tam, ss=4, raio=0.22):
    linhas = []
    esc = 72.0 / tam            # janela visível de 72 (centro 18..90) mapeada para o tamanho final
    for j in range(tam):
        lin = bytearray([0])
        for i in range(tam):
            r = g = b = a = 0
            for sj in range(ss):
                for si in range(ss):
                    px, py = i + (si + .5) / ss, j + (sj + .5) / ss
                    # máscara de quadrado arredondado
                    rr = raio * tam
                    qx = min(px, tam - px); qy = min(py, tam - py)
                    if qx < rr and qy < rr and (rr - qx) ** 2 + (rr - qy) ** 2 > rr * rr: continue
                    c = cor_no_ponto(18 + px * esc, 18 + py * esc)
                    r += c[0]; g += c[1]; b += c[2]; a += 255
            n = ss * ss
            if a: lin += bytes((r * 255 // a, g * 255 // a, b * 255 // a, a // n))
            else: lin += bytes(4)
        linhas.append(bytes(lin))
    def chunk(t, d): return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d) & 0xFFFFFFFF)
    dados = (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", tam, tam, 8, 6, 0, 0, 0))
             + chunk(b"IDAT", zlib.compress(b"".join(linhas), 9)) + chunk(b"IEND", b""))
    open(caminho, "wb").write(dados)

res = "app/src/main/res"
for pasta, tam in (("mdpi", 48), ("hdpi", 72), ("xhdpi", 96), ("xxhdpi", 144), ("xxxhdpi", 192)):
    png(f"{res}/mipmap-{pasta}/ic_launcher.png", tam)
png("app/src/main/ic_launcher-playstore.png", 512, ss=3)
print("ícones gerados")
